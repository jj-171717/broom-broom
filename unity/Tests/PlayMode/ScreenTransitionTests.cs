using System.Collections;
using System.Collections.Generic;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.TestTools;
using UnityEngine.EventSystems;
using UnityEngine.UI;

namespace RacingArt.Tests
{
    public sealed class ScreenTransitionTests
    {
        private GameObject flow;
        private GameObject tapCanvas;
        private CanvasGroup garage;
        private CanvasGroup race;
        private ScreenTransition transition;
        private float originalTimeScale;

        [SetUp]
        public void CreateScreens()
        {
            originalTimeScale = Time.timeScale;
            flow = new GameObject("Screen flow");
            flow.SetActive(false);
            garage = AddPanel("Garage");
            race = AddPanel("Race");
            transition = flow.AddComponent<ScreenTransition>();
            transition.Bind(garage, race, 0.08f);
            flow.SetActive(true);
        }

        [TearDown]
        public void RemoveScreens()
        {
            Time.timeScale = originalTimeScale;
            Object.Destroy(flow);
            Object.Destroy(tapCanvas);
        }

        [UnityTest]
        public IEnumerator ReversalUsesCurrentAlphaAndCompletesWhilePaused()
        {
            Time.timeScale = 0f;
            transition.ShowRace(true);
            AssertInput(false, false);
            transition.Advance(0.04f);
            Assert.That(race.alpha, Is.EqualTo(0.5f).Within(0.001f));
            float alphaBeforeReversal = race.alpha;
            transition.ShowRace(false);
            Assert.That(race.alpha, Is.EqualTo(alphaBeforeReversal));
            AssertInput(false, false);
            yield return new WaitForSecondsRealtime(0.2f);
            Assert.That(race.alpha, Is.Zero);
            AssertInput(true, false);
        }

        [UnityTest]
        public IEnumerator TappingRaceTwicePreservesProgressAndInputOwnership()
        {
            transition.ShowRace();
            transition.Advance(0.04f);
            Assert.That(race.alpha, Is.EqualTo(0.5f).Within(0.001f));
            float alphaBeforeSecondTap = race.alpha;
            transition.ShowRace();
            Assert.That(race.alpha, Is.EqualTo(alphaBeforeSecondTap));
            yield return new WaitForSecondsRealtime(0.2f);
            AssertInput(false, true);
            transition.ShowRace();
            AssertInput(false, true);
        }

        [UnityTest]
        public IEnumerator ReducedMotionAndDisableSettleLatestDestination()
        {
            transition.ShowRace(true);
            transition.SetReducedMotion(true);
            Assert.That(race.alpha, Is.EqualTo(1f));
            AssertInput(false, true);
            transition.SetReducedMotion(false);
            transition.ShowRace(false);
            transition.enabled = false;
            Assert.That(garage.alpha, Is.EqualTo(1f));
            AssertInput(false, false);
            transition.enabled = true;
            yield return null;
            AssertInput(true, false);
        }

        [UnityTest]
        public IEnumerator InputShieldCatchesTapsDuringFadeAndReleasesOnSettleOrDisable()
        {
            GraphicRaycaster raycaster = AddRaycaster();
            Image gameplay = AddImage(raycaster.transform, "Gameplay");
            Image shield = AddTransparentShield(raycaster.transform);
            yield return null;
            Assert.That(TopHit(raycaster), Is.SameAs(gameplay.gameObject));
            transition.ShowRace();
            Assert.That(TopHit(raycaster), Is.SameAs(shield.gameObject));
            Assert.That(transition.RaceOwnsInput, Is.False);
            transition.SetReducedMotion(true);
            Assert.That(TopHit(raycaster), Is.SameAs(gameplay.gameObject));
            Assert.That(transition.RaceOwnsInput, Is.True);
            AssertDisabledReleasesShield(raycaster, gameplay, shield);
        }

        private void AssertDisabledReleasesShield(GraphicRaycaster raycaster, Image gameplay, Image shield)
        {
            transition.SetReducedMotion(false);
            transition.ShowGarage();
            Assert.That(TopHit(raycaster), Is.SameAs(shield.gameObject));
            transition.enabled = false;
            Assert.That(TopHit(raycaster), Is.SameAs(gameplay.gameObject));
            Assert.That(transition.RaceOwnsInput, Is.False);
        }

        private Image AddTransparentShield(Transform parent)
        {
            Image shield = AddImage(parent, "Input shield");
            shield.color = Color.clear;
            shield.canvasRenderer.cullTransparentMesh = false;
            transition.SetInputShield(shield);
            return shield;
        }

        private GraphicRaycaster AddRaycaster()
        {
            tapCanvas = new GameObject("Canvas", typeof(RectTransform), typeof(Canvas), typeof(GraphicRaycaster));
            return tapCanvas.GetComponent<GraphicRaycaster>();
        }

        private static Image AddImage(Transform parent, string imageName)
        {
            var image = new GameObject(imageName, typeof(RectTransform), typeof(Image));
            var rect = (RectTransform)image.transform;
            rect.SetParent(parent, false);
            rect.anchorMin = Vector2.zero;
            rect.anchorMax = Vector2.one;
            rect.offsetMin = Vector2.zero;
            rect.offsetMax = Vector2.zero;
            return image.GetComponent<Image>();
        }

        private static GameObject TopHit(GraphicRaycaster raycaster)
        {
            var hits = new List<RaycastResult>();
            var click = new PointerEventData(null);
            click.position = new Vector2(Screen.width * 0.5f, Screen.height * 0.5f);
            raycaster.Raycast(click, hits);
            Assert.That(hits, Is.Not.Empty);
            return hits[0].gameObject;
        }

        private CanvasGroup AddPanel(string panelName)
        {
            var panel = new GameObject(panelName, typeof(RectTransform), typeof(CanvasGroup));
            panel.transform.SetParent(flow.transform, false);
            return panel.GetComponent<CanvasGroup>();
        }

        private void AssertInput(bool garageOwnsInput, bool raceOwnsInput)
        {
            Assert.That(garage.interactable, Is.EqualTo(garageOwnsInput));
            Assert.That(garage.blocksRaycasts, Is.EqualTo(garageOwnsInput));
            Assert.That(race.interactable, Is.EqualTo(raceOwnsInput));
            Assert.That(race.blocksRaycasts, Is.EqualTo(raceOwnsInput));
        }
    }
}
