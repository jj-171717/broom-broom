# One pose owner per wheel

Use a metre-scale +Z forward, +Y up, +X right root. Keep the visual shell on a sibling of the wheel mounts. Use neutral suspension → steering → spin → mesh correction. Mirror the mesh in the DCC while retaining right-handed pivots. A caliper follows steer and suspension, a disc also follows spin.

**Choose one source.** With [WheelCollider.GetWorldPose](https://docs.unity3d.com/6000.0/Documentation/ScriptReference/WheelCollider.GetWorldPose.html), apply world position and rotation to an aligned visual pivot. It already includes suspension, steer and roll. With authored or custom physics, feed the [examples](../unity/README.md) per-wheel telemetry instead. Never add visual spin twice.

- Project each hub's point velocity onto its steered forward vector. Integrate signed metres divided by loaded radius in radians. A forward metre at .34 m radius is +168.52° about X. Reverse cancels it. In a turn the outer wheel travels farther. For lockup, airborne spin or burnouts prefer simulated angular speed, converting RPM × 6 to degrees/s. Reset pose history after a teleport.
- Use actual left and right steer angles. For wheelbase L, track T and absolute rear-centre turn radius R greater than T/2, inner angle is atan(L/(R−T/2)), outer uses R+T/2. Assign inner to turn side, apply signed yaw. Reverse changes spin, steering still reflects rack position.
- Measure travel relative to ride height along local up. Clamp to measured bump and droop limits. Sweep both locks at both extremes with shell lean, inspecting inside arches, brake hoses and ground contact. Correct geometry or travel if they intersect. A clamp alone cannot prove clearance.
- Sample physics on fixed ticks, interpolate two snapshots for display and follow the rendered root in LateUpdate. Use one clock for pose and wheel phase. Store unwrapped angles or RPM for replay to avoid shortest-arc reversal. At a cut reset damping and emit no false acceleration.

## Sell mass without hiding the corner

For an arcade shell only, filter longitudinal and lateral acceleration with weight 1 − exp(−dt/τ), τ about .12 s. Under +Z acceleration lift the nose (negative X), under braking dip it. A right turn leans left (positive Z rotation). Start with ±2° pitch, ±3° roll, then compare to suspension video. Remove duplicate lean if physics already moves the body. Drive rear lamps from actual braking demand with a small deadband, including braking in reverse. Keep running lamps distinct.

Start from the [chase brief](../briefs/interface.md). Aim towards the road tangent roughly half a second ahead. Sphere-cast to shorten the camera arm at walls, ease out after clearance and test a crash against a wall. Use passing markings and audio before adding 3–5° of speed FOV. Keep the horizon stable. Reduced motion fixes FOV, removes shake, blur and forced orbit, and retains turn cues.

**Regression strip.** Replay equal distance at 30/60/120 updates, forward then reverse, one-wheel bump, hard brake, jump, wall reset and pause. Compare accumulated phase, lamp state, clearance and camera recovery. Log at source ticks as well as display frames to distinguish wheel aliasing from bad integration.
