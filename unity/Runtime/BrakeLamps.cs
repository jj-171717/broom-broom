using UnityEngine;

namespace RacingArt
{
    [DisallowMultipleComponent]
    public sealed class BrakeLamps : MonoBehaviour
    {
        [SerializeField] private Renderer[] litOverlays = new Renderer[0];
        [SerializeField, Range(0.01f, 1f)] private float threshold = 0.2f;
        private bool lit;

        private void OnEnable()
        {
            SetLit(false);
        }

        private void OnDisable()
        {
            SetLit(false);
        }

        public void Apply(float serviceBrake)
        {
            bool shouldLight = isActiveAndEnabled && ShouldLight(serviceBrake, threshold);
            if (lit != shouldLight)
                SetLit(shouldLight);
        }

        public static bool ShouldLight(float serviceBrake, float threshold)
        {
            return Mathf.Clamp01(serviceBrake) >= Mathf.Clamp(threshold, 0.01f, 1f);
        }

        private void SetLit(bool isLit)
        {
            lit = isLit;
            foreach (Renderer overlay in litOverlays)
            {
                if (overlay != null)
                    overlay.enabled = isLit;
            }
        }
    }
}
