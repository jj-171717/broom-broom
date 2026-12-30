using TMPro;
using UnityEngine;

namespace RacingArt
{
    public enum SpeedUnit
    {
        KilometresPerHour,
        MilesPerHour
    }

    [DisallowMultipleComponent]
    public sealed class SpeedHud : MonoBehaviour
    {
        [SerializeField] private TMP_Text speedText;
        [SerializeField] private TMP_Text unitText;
        [SerializeField] private SpeedUnit unit;
        private int displayedSpeed = -1;

        private void OnEnable()
        {
            unitText.text = unit == SpeedUnit.MilesPerHour ? "mph" : "km/h";
            displayedSpeed = -1;
            Apply(0f);
        }

        public void Apply(float signedMetresPerSecond)
        {
            int speed = DisplaySpeed(signedMetresPerSecond, unit);
            if (speed == displayedSpeed)
                return;
            displayedSpeed = speed;
            speedText.SetText("{0}", speed);
        }

        public static int DisplaySpeed(float signedMetresPerSecond, SpeedUnit unit)
        {
            float factor = unit == SpeedUnit.MilesPerHour ? 2.2369363f : 3.6f;
            return Mathf.RoundToInt(Mathf.Abs(signedMetresPerSecond) * factor);
        }
    }
}
