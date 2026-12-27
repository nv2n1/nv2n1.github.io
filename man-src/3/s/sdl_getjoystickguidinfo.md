---
title: "SDL_GetJoystickGUIDInfo(3)"
name: "sdl_getjoystickguidinfo"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_getjoystickguidinfo/"
description: "SDL_GetJoystickGUIDInfo – Get the device information encoded in a SDL_GUID structure."
---

<p>SDL_GetJoystickGUIDInfo – Get the device information encoded in a <b>SDL_GUID</b> structure.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
void SDL_GetJoystickGUIDInfo(SDL_GUID guid, Uint16 *vendor, Uint16 *product, Uint16 *version, Uint16 *crc16);</code></pre><h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>guid</i></dt> 
<dd>the <b>SDL_GUID</b> you wish to get info about.</dd> 
<dt><i>vendor</i></dt> 
<dd>a pointer filled in with the device VID, or 0 if not available.</dd> 
<dt><i>product</i></dt> 
<dd>a pointer filled in with the device PID, or 0 if not available.</dd> 
<dt><i>version</i></dt> 
<dd>a pointer filled in with the device version, or 0 if not available.</dd> 
<dt><i>crc16</i></dt> 
<dd>a pointer filled in with a CRC used to distinguish different products with the same VID/PID, or 0 if not available.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetJoystickGUIDForID</b>(3)</p>
