using UnityEngine;
using UnityEngine.UI;

[assembly: System.Runtime.CompilerServices.InternalsVisibleTo("RacingArt.Tests.PlayMode")]

namespace RacingArt
{
    [DisallowMultipleComponent]
    public sealed class ScreenTransition : MonoBehaviour
    {
        [SerializeField] private CanvasGroup garage;
        [SerializeField] private CanvasGroup race;
        [SerializeField, Min(0f)] private float durationSeconds = 0.16f;
        [SerializeField] private bool reducedMotion;
        [SerializeField] private Graphic inputShield;

        private bool raceRequested;
        private float raceAlpha;
        private float Destination => raceRequested ? 1f : 0f;
        private bool IsSettled => raceAlpha == Destination;

        public bool RaceOwnsInput => isActiveAndEnabled && IsSettled && raceRequested;

        public void Bind(CanvasGroup garagePanel, CanvasGroup racePanel, float seconds)
        {
            garage = garagePanel;
            race = racePanel;
            durationSeconds = Mathf.Max(0f, seconds);
            Settle();
        }

        public void SetInputShield(Graphic shield)
        {
            if (inputShield != null)
                inputShield.raycastTarget = false;
            inputShield = shield;
            Render();
        }

        private void OnEnable()
        {
            Settle();
        }

        private void OnDisable()
        {
            Settle();
        }

        public void ShowGarage()
        {
            ShowRace(false);
        }

        public void ShowRace()
        {
            ShowRace(true);
        }

        public void ShowRace(bool showRace)
        {
            raceRequested = showRace;
            Refresh();
        }

        public void SetReducedMotion(bool enabled)
        {
            reducedMotion = enabled;
            Refresh();
        }

        private void Update()
        {
            Advance(Time.unscaledDeltaTime);
        }

        internal void Advance(float elapsedSeconds)
        {
            if (IsSettled)
                return;
            if (durationSeconds <= 0f)
            {
                Settle();
                return;
            }
            raceAlpha = Mathf.MoveTowards(raceAlpha, Destination, elapsedSeconds / durationSeconds);
            Render();
        }

        private void Refresh()
        {
            if (reducedMotion || durationSeconds <= 0f || !isActiveAndEnabled)
                Settle();
            else
                Render();
        }

        private void Settle()
        {
            raceAlpha = Destination;
            Render();
        }

        private void Render()
        {
            SetPanel(garage, 1f - raceAlpha, isActiveAndEnabled && IsSettled && !raceRequested);
            SetPanel(race, raceAlpha, RaceOwnsInput);
            if (inputShield != null)
                inputShield.raycastTarget = isActiveAndEnabled && !IsSettled;
        }

        private static void SetPanel(CanvasGroup panel, float alpha, bool ownsInput)
        {
            if (panel == null)
                return;
            panel.alpha = alpha;
            panel.blocksRaycasts = ownsInput;
            panel.interactable = ownsInput;
        }
    }
}
