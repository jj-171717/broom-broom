using UnityEngine;

namespace RacingArt
{
    [DisallowMultipleComponent]
    public sealed class WheelVisual : MonoBehaviour
    {
        [SerializeField] private Transform travelPivot;
        [SerializeField] private Transform steerPivot;
        [SerializeField] private Transform rollPivot;
        [SerializeField, Min(0.001f)] private float radiusMetres = 0.34f;
        [SerializeField, Min(0f)] private float reboundMetres = 0.05f;
        [SerializeField, Min(0f)] private float bumpMetres = 0.07f;

        private Vector3 restPosition;
        private Quaternion restSteering;
        private Quaternion restRoll;
        private float rollDegrees;

        private void Awake()
        {
            if (travelPivot != null && steerPivot != null && rollPivot != null)
                CaptureRestPose();
        }

        public void Bind(Transform travel, Transform steer, Transform roll)
        {
            travelPivot = travel;
            steerPivot = steer;
            rollPivot = roll;
            CaptureRestPose();
        }

        private void CaptureRestPose()
        {
            rollDegrees = 0f;
            restPosition = travelPivot.localPosition;
            restSteering = steerPivot.localRotation;
            restRoll = rollPivot.localRotation;
        }

        public void Apply(float signedDistanceMetres, float steeringDegrees, float signedTravelMetres)
        {
            float travel = ClampTravel(signedTravelMetres, reboundMetres, bumpMetres);
            travelPivot.localPosition = restPosition + Vector3.up * travel;
            steerPivot.localRotation = restSteering * Quaternion.AngleAxis(steeringDegrees, Vector3.up);
            rollDegrees = (rollDegrees + RollDegrees(signedDistanceMetres, radiusMetres)) % 360f;
            rollPivot.localRotation = restRoll * Quaternion.AngleAxis(rollDegrees, Vector3.right);
        }

        public static float RollDegrees(float signedDistanceMetres, float radiusMetres)
        {
            return signedDistanceMetres / Mathf.Max(radiusMetres, 0.001f) * Mathf.Rad2Deg;
        }

        public static float ClampTravel(float signedTravelMetres, float reboundMetres, float bumpMetres)
        {
            return Mathf.Clamp(signedTravelMetres, -Mathf.Max(0f, reboundMetres), Mathf.Max(0f, bumpMetres));
        }
    }
}
