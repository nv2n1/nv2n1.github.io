---
title: "SDL_SensorType(3)"
name: "sdl_sensortype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_sensortype/"
description: "SDL_SensorType – The different sensors defined by SDL."
---

<p>SDL_SensorType – The different sensors defined by SDL.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_sensor.h&gt;
typedef enum SDL_SensorType
{
    SDL_SENSOR_INVALID = -1,    /**&lt; Returned for an invalid sensor */
    SDL_SENSOR_UNKNOWN,         /**&lt; Unknown sensor type */
    SDL_SENSOR_ACCEL,           /**&lt; Accelerometer */
    SDL_SENSOR_GYRO,            /**&lt; Gyroscope */
    SDL_SENSOR_ACCEL_L,         /**&lt; Accelerometer for left Joy-Con controller and Wii nunchuk */
    SDL_SENSOR_GYRO_L,          /**&lt; Gyroscope for left Joy-Con controller */
    SDL_SENSOR_ACCEL_R,         /**&lt; Accelerometer for right Joy-Con controller */
    SDL_SENSOR_GYRO_R,          /**&lt; Gyroscope for right Joy-Con controller */
    SDL_SENSOR_COUNT
} SDL_SensorType;</code></pre><h2>DESCRIPTION</h2>
<p>Additional sensors may be available, using platform dependent semantics.</p>
<p>Here are the additional Android sensors:</p>
<p>https://developer.android.com/reference/android/hardware/SensorEvent.html#values</p>
<p>Accelerometer sensor notes:</p>
<p>The accelerometer returns the current acceleration in SI meters per second squared. This measurement includes the force of gravity, so a device at rest will have an value of <b>SDL_STANDARD_GRAVITY</b> away from the center of the earth, which is a positive Y value.</p>
<p>• <b>values[0]</b>: Acceleration on the x axis</p>
<p>• <b>values[1]</b>: Acceleration on the y axis</p>
<p>• <b>values[2]</b>: Acceleration on the z axis</p>
<p>For phones and tablets held in natural orientation and game controllers held in front of you, the axes are defined as follows:</p>
<p>• -X ... +X : left ... right</p>
<p>• -Y ... +Y : bottom ... top</p>
<p>• -Z ... +Z : farther ... closer</p>
<p>The accelerometer axis data is not changed when the device is rotated.</p>
<p>Gyroscope sensor notes:</p>
<p>The gyroscope returns the current rate of rotation in radians per second. The rotation is positive in the counter-clockwise direction. That is, an observer looking from a positive location on one of the axes would see positive rotation on that axis when it appeared to be rotating counter-clockwise.</p>
<p>• <b>values[0]</b>: Angular speed around the x axis (pitch)</p>
<p>• <b>values[1]</b>: Angular speed around the y axis (yaw)</p>
<p>• <b>values[2]</b>: Angular speed around the z axis (roll)</p>
<p>For phones and tablets held in natural orientation and game controllers held in front of you, the axes are defined as follows:</p>
<p>• -X ... +X : left ... right</p>
<p>• -Y ... +Y : bottom ... top</p>
<p>• -Z ... +Z : farther ... closer</p>
<p>The gyroscope axis data is not changed when the device is rotated.</p>
 <h2>AVAILABILITY</h2>
<p>This enum is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetCurrentDisplayOrientation</b>(3)</p>
