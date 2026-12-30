using NUnit.Framework;
using UnityEngine;

namespace RacingArt.Tests
{
    public sealed class VehicleDisplayTests
    {
        [TestCase(1f, 90f)]
        [TestCase(-1f, -90f)]
        public void WheelMakesAQuarterTurnForSignedQuarterCircumference(float direction, float expected)
        {
            const float radius = 0.34f;
            float metres = direction * Mathf.PI * radius / 2f;
            Assert.That(WheelVisual.RollDegrees(metres, radius), Is.EqualTo(expected).Within(0.001f));
        }

        [TestCase(0.25f, 0.07f)]
        [TestCase(-0.25f, -0.05f)]
        [TestCase(0.02f, 0.02f)]
        public void SuspensionRespectsAsymmetricLimits(float request, float expected)
        {
            Assert.That(WheelVisual.ClampTravel(request, 0.05f, 0.07f), Is.EqualTo(expected));
        }

        [TestCase(10f, SpeedUnit.KilometresPerHour, 36)]
        [TestCase(-10f, SpeedUnit.KilometresPerHour, 36)]
        [TestCase(10f, SpeedUnit.MilesPerHour, 22)]
        public void HudDisplaysSpeedMagnitudeInTheSelectedUnit(float speed, SpeedUnit unit, int expected)
        {
            Assert.That(SpeedHud.DisplaySpeed(speed, unit), Is.EqualTo(expected));
        }

        [TestCase(0f, false)]
        [TestCase(0.19f, false)]
        [TestCase(0.2f, true)]
        public void BrakeLampsTurnOnAtTheConfiguredThreshold(float amount, bool expected)
        {
            Assert.That(BrakeLamps.ShouldLight(amount, 0.2f), Is.EqualTo(expected));
        }
    }
}
