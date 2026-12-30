using NUnit.Framework;
using UnityEngine;

namespace RacingArt.Tests
{
    public sealed class WheelVisualTests
    {
        private GameObject car;

        [SetUp]
        public void CreateCar()
        {
            car = new GameObject("Car");
            car.transform.rotation = Quaternion.AngleAxis(47f, Vector3.up);
        }

        [TearDown]
        public void RemoveCar()
        {
            Object.Destroy(car);
        }

        [Test]
        public void SteerTurnsLocalYAndRollReversesOnLocalX()
        {
            Transform travel = AddPivot(car.transform, "Travel");
            Transform steer = AddPivot(travel, "Steer");
            Transform roll = AddPivot(steer, "Roll");
            var wheel = car.AddComponent<WheelVisual>();
            travel.localPosition = new Vector3(0.8f, 0.34f, 1.36f);
            wheel.Bind(travel, steer, roll);
            float quarterTurn = Mathf.PI * 0.34f / 2f;
            wheel.Apply(quarterTurn, 30f, 0.5f);
            AssertWheelAngles(steer, roll, 30f, 90f);
            Assert.That(travel.localPosition.y, Is.EqualTo(0.41f).Within(0.001f));
            wheel.Apply(-quarterTurn, -20f, -0.5f);
            AssertWheelAngles(steer, roll, -20f, 0f);
            Assert.That(travel.localPosition.y, Is.EqualTo(0.29f).Within(0.001f));
        }

        private static Transform AddPivot(Transform parent, string pivotName)
        {
            Transform pivot = new GameObject(pivotName).transform;
            pivot.SetParent(parent, false);
            return pivot;
        }

        private static void AssertWheelAngles(Transform steer, Transform roll, float yaw, float spin)
        {
            Quaternion steering = Quaternion.AngleAxis(yaw, Vector3.up);
            Quaternion rolling = Quaternion.AngleAxis(spin, Vector3.right);
            Assert.That(Quaternion.Angle(steer.localRotation, steering), Is.LessThan(0.05f));
            Assert.That(Quaternion.Angle(roll.localRotation, rolling), Is.LessThan(0.05f));
        }
    }
}
