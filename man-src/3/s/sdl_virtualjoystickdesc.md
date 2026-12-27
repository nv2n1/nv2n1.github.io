---
title: "SDL_VirtualJoystickDesc(3)"
name: "sdl_virtualjoystickdesc"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_virtualjoystickdesc/"
description: "SDL_VirtualJoystickDesc – The structure that describes a virtual joystick."
---

<p>SDL_VirtualJoystickDesc – The structure that describes a virtual joystick.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_joystick.h&gt;
typedef struct SDL_VirtualJoystickDesc
{
    Uint32 version;     /**&lt; the version of this interface */
    Uint16 type;        /**&lt; `SDL_JoystickType` */
    Uint16 padding;     /**&lt; unused */
    Uint16 vendor_id;   /**&lt; the USB vendor ID of this joystick */
    Uint16 product_id;  /**&lt; the USB product ID of this joystick */
    Uint16 naxes;       /**&lt; the number of axes on this joystick */
    Uint16 nbuttons;    /**&lt; the number of buttons on this joystick */
    Uint16 nballs;      /**&lt; the number of balls on this joystick */
    Uint16 nhats;       /**&lt; the number of hats on this joystick */
    Uint16 ntouchpads;  /**&lt; the number of touchpads on this joystick, requires `touchpads` to point at valid descriptions */
    Uint16 nsensors;    /**&lt; the number of sensors on this joystick, requires `sensors` to point at valid descriptions */
    Uint16 padding2[2]; /**&lt; unused */
    Uint32 button_mask; /**&lt; A mask of which buttons are valid for this controller
                             e.g. (1 &lt;&lt; SDL_GAMEPAD_BUTTON_SOUTH) */
    Uint32 axis_mask;   /**&lt; A mask of which axes are valid for this controller
                             e.g. (1 &lt;&lt; SDL_GAMEPAD_AXIS_LEFTX) */
    const char *name;   /**&lt; the name of the joystick */
    const SDL_VirtualJoystickTouchpadDesc *touchpads;   /**&lt; A pointer to an array of touchpad descriptions, required if `ntouchpads` is &gt; 0 */
    const SDL_VirtualJoystickSensorDesc *sensors;       /**&lt; A pointer to an array of sensor descriptions, required if `nsensors` is &gt; 0 */
    void *userdata;     /**&lt; User data pointer passed to callbacks */
    void (SDLCALL *Update)(void *userdata); /**&lt; Called when the joystick state should be updated */
    void (SDLCALL *SetPlayerIndex)(void *userdata, int player_index); /**&lt; Called when the player index is set */
    bool (SDLCALL *Rumble)(void *userdata, Uint16 low_frequency_rumble, Uint16 high_frequency_rumble); /**&lt; Implements SDL_RumbleJoystick() */
    bool (SDLCALL *RumbleTriggers)(void *userdata, Uint16 left_rumble, Uint16 right_rumble); /**&lt; Implements SDL_RumbleJoystickTriggers() */
    bool (SDLCALL *SetLED)(void *userdata, Uint8 red, Uint8 green, Uint8 blue); /**&lt; Implements SDL_SetJoystickLED() */
    bool (SDLCALL *SendEffect)(void *userdata, const void *data, int size); /**&lt; Implements SDL_SendJoystickEffect() */
    bool (SDLCALL *SetSensorsEnabled)(void *userdata, bool enabled); /**&lt; Implements SDL_SetGamepadSensorEnabled() */
    void (SDLCALL *Cleanup)(void *userdata); /**&lt; Cleans up the userdata when the joystick is detached */
} SDL_VirtualJoystickDesc;</code></pre><h2>DESCRIPTION</h2>
<p>This structure should be initialized using <b>SDL_INIT_INTERFACE</b>(). All elements of this structure are optional.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_AttachVirtualJoystick</b>(3), <b>SDL_INIT_INTERFACE</b>(3), <b>SDL_VirtualJoystickSensorDesc</b>(3type), <b>SDL_VirtualJoystickTouchpadDesc</b>(3type)</p>
