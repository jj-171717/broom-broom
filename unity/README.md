# Unity 6 URP integration

Copy this directory into `Assets/RacingArt` in a Unity 6 URP project. Use the project's Unity UI package and TextMesh Pro essentials for the uGUI sample. Install Unity Test Framework through Package Manager if the host project does not already include it. Open **Window → General → Test Runner** to run the EditMode and PlayMode tabs.

## Car visual wiring

Use a metre-scale vehicle root with +Z forward and +Y up. Use unit-scale, axis-aligned pivot wrappers and correct imported mesh orientation on a child. Create the following chain at each axle end.

```text
Vehicle
  WheelTravel   local Y suspension travel
    WheelSteer  local Y steering
      WheelRoll local X wheel rotation
        Tyre and rim
      Caliper
```

Add one `WheelVisual` per chain. Assign its three pivots and set the loaded wheel radius, rebound and bump in metres. The initial local transforms define the rest pose. Dynamically assembled rigs can call `Bind(travel, steer, roll)` after laying out the pivots. A negative travel request extends the suspension and a positive request compresses it. Apply zero steering to fixed rear wheels. Use a rotor on the roll pivot and keep the caliper under the steer pivot.

Call `Apply(distanceMetres, steerDegrees, travelMetres)` once per visual update after your driving controller has sampled the wheel. Pass signed distance covered since the previous visual update. Use wheel RPM × 2π × radius ÷ 60 × elapsed seconds when wheel RPM is available and its sign follows the local +X axle. A simpler chassis approximation uses `Vector3.Dot(body.linearVelocity, car.forward) * Time.deltaTime`. Feed each wheel its own travel from your suspension solver, expressed as signed local Y displacement from rest. Keep the physics update in the driving controller and sample its latest state in `LateUpdate`.

Add `BrakeLamps` to the vehicle. Assign separate renderers for the bright brake surfaces above the base tail-lamp geometry. Use a shared URP material with painted or emissive lamp colour, and inspect with your actual camera exposure. Set the brake threshold and pass the controller's service-brake command, clamped to 0–1 by the component, to `Apply`. The trigger defaults to 0.2. The lit overlays switch off when the component is disabled.

## Garage, race and HUD wiring

1. Place two sibling `CanvasGroup` panel roots beneath a safe-area layout on a uGUI canvas with a Graphic Raycaster and an EventSystem. Keep both active and place `ScreenTransition` on their common parent. Assign both groups and the full-distance fade duration in seconds.
2. Connect the garage Race button to `ShowRace()` and the return button to `ShowGarage()`. Use `SetReducedMotion(bool)` when the saved setting loads and whenever it changes. Programmatic setup can call `Bind(garage, race, seconds)` once before the screen is shown.
3. For pointer-driven gameplay, assign a stretched full-screen Image as the **Input Shield**. Place it above both panels and any gameplay raycast targets, outside the two panel groups. Give it transparent colour and turn off **Cull Transparent Mesh** on its Canvas Renderer. Keep it active and let the component toggle **Raycast Target**. Programmatic setup can call `SetInputShield(image)` after `Bind`.
4. Gate the driving action map or direct controller input on both `RaceOwnsInput` and the authoritative race phase being Racing before applying commands to the vehicle. Clear held controls whenever the gate closes and require a fresh press after it opens. The fade locks both panels and the shield catches pointer hits during travel. A reversal continues from the current opacity. Reduced motion and disable settle the latest request and release the shield. The component restores panel input when re-enabled.
5. Assign `SpeedHud` two TextMesh Pro labels for speed and unit. Select km/h or mph in the inspector. Feed signed metres per second to `Apply`. The readout shows the rounded magnitude and updates the digits when the displayed integer changes.

## Check the integration

- Hold throttle from the garage through the completed fade and countdown. Expect no torque until GO and a new press.
- Advance a wheel by one quarter circumference, then reverse by the same distance. Expect +90° local X followed by a return to the rest angle. Check full bump and rebound under steering lock, including the opposite side.
- Hold the brake while stationary and release it. Expect the bright overlay to follow the brake command. Verify the base lamps and the contrast in bright and shaded road sections.
- Feed ±10 m/s and check 36 km/h or 22 mph. Verify both digits and unit in a cutout-safe landscape frame.
- Set `Time.timeScale` to zero, request a race and reverse the request during the fade. Toggle reduced motion during the next fade and disable and re-enable the component. Tap over a gameplay control during the fade. Expect the shield to receive the hit, then the newest destination to own input when the transition settles.
- Run the included Unity suites in the importer project. This workspace has no Unity editor. Actual import, engine execution, phone-size appearance and sustained mobile performance require separate checks.
