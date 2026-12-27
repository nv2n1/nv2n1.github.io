---
title: "SDL_AddGamepadMapping(3)"
name: "sdl_addgamepadmapping"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_addgamepadmapping/"
description: "SDL_AddGamepadMapping – Add support for gamepads that SDL is unaware of or change the binding of an existing gamepad."
---

<p>SDL_AddGamepadMapping – Add support for gamepads that SDL is unaware of or change the binding of an existing gamepad.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
int SDL_AddGamepadMapping(const char *mapping);</code></pre><h2>DESCRIPTION</h2>
<p>The mapping string has the format &quot;GUID,name,mapping&quot;, where GUID is the string value from <b>SDL_GUIDToString</b>(), name is the human readable string for the device and mappings are gamepad mappings to joystick ones. Under Windows there is a reserved GUID of &quot;xinput&quot; that covers all XInput devices. The mapping format for joystick is:</p>
<p>• <b>bX</b>: a joystick button, index X</p>
<p>• <b>hX.Y</b>: hat X with value Y</p>
<p>• <b>aX</b>: axis X of the joystick</p>
<p>Buttons can be used as a gamepad axes and vice versa.</p>
<p>If a device with this GUID is already plugged in, SDL will generate an <b>SDL_EVENT_GAMEPAD_ADDED</b> event.</p>
<p>This string shows an example of a valid mapping for a gamepad:</p>

<dl> 
 
<dd> <pre>&quot;341a3608000000000000504944564944,Afterglow PS3 Controller,a:b1,b:b2,y:b3,x:b0,start:b9,guide:b12,back:b8,dpup:h0.1,dpleft:h0.8,dpdown:h0.4,dpright:h0.2,leftshoulder:b4,rightshoulder:b5,leftstick:b10,rightstick:b11,leftx:a0,lefty:a1,rightx:a2,righty:a3,lefttrigger:b6,righttrigger:b7&quot;
    </pre> </dd>
</dl> <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>mapping</i></dt> 
<dd>the mapping string.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns 1 if a new mapping is added, 0 if an existing mapping is updated, -1 on failure; call <b>SDL_GetError</b>() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AddGamepadMappingsFromFile</b>(3), <b>SDL_AddGamepadMappingsFromIO</b>(3), <b>SDL_GetGamepadMapping</b>(3), <b>SDL_GetGamepadMappingForGUID</b>(3), <b>SDL_HINT_GAMECONTROLLERCONFIG</b>(3), <b>SDL_HINT_GAMECONTROLLERCONFIG_FILE</b>(3), <b>SDL_EVENT_GAMEPAD_ADDED</b>(3)</p>
