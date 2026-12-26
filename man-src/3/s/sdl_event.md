---
title: "sdl_event(3)"
name: "sdl_event"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_event/"
description: "SDL_Event – The structure for all events in SDL."
---

<p>SDL_Event – The structure for all events in SDL.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_events.h&gt;
typedef union SDL_Event
{
    Uint32 type;                            /**&lt; Event type, shared with all events, Uint32 to cover user events which are not in the SDL_EventType enumeration */
    SDL_CommonEvent common;                 /**&lt; Common event data */
    SDL_DisplayEvent display;               /**&lt; Display event data */
    SDL_WindowEvent window;                 /**&lt; Window event data */
    SDL_KeyboardDeviceEvent kdevice;        /**&lt; Keyboard device change event data */
    SDL_KeyboardEvent key;                  /**&lt; Keyboard event data */
    SDL_TextEditingEvent edit;              /**&lt; Text editing event data */
    SDL_TextEditingCandidatesEvent edit_candidates; /**&lt; Text editing candidates event data */
    SDL_TextInputEvent text;                /**&lt; Text input event data */
    SDL_MouseDeviceEvent mdevice;           /**&lt; Mouse device change event data */
    SDL_MouseMotionEvent motion;            /**&lt; Mouse motion event data */
    SDL_MouseButtonEvent button;            /**&lt; Mouse button event data */
    SDL_MouseWheelEvent wheel;              /**&lt; Mouse wheel event data */
    SDL_JoyDeviceEvent jdevice;             /**&lt; Joystick device change event data */
    SDL_JoyAxisEvent jaxis;                 /**&lt; Joystick axis event data */
    SDL_JoyBallEvent jball;                 /**&lt; Joystick ball event data */
    SDL_JoyHatEvent jhat;                   /**&lt; Joystick hat event data */
    SDL_JoyButtonEvent jbutton;             /**&lt; Joystick button event data */
    SDL_JoyBatteryEvent jbattery;           /**&lt; Joystick battery event data */
    SDL_GamepadDeviceEvent gdevice;         /**&lt; Gamepad device event data */
    SDL_GamepadAxisEvent gaxis;             /**&lt; Gamepad axis event data */
    SDL_GamepadButtonEvent gbutton;         /**&lt; Gamepad button event data */
    SDL_GamepadTouchpadEvent gtouchpad;     /**&lt; Gamepad touchpad event data */
    SDL_GamepadSensorEvent gsensor;         /**&lt; Gamepad sensor event data */
    SDL_AudioDeviceEvent adevice;           /**&lt; Audio device event data */
    SDL_CameraDeviceEvent cdevice;          /**&lt; Camera device event data */
    SDL_SensorEvent sensor;                 /**&lt; Sensor event data */
    SDL_QuitEvent quit;                     /**&lt; Quit request event data */
    SDL_UserEvent user;                     /**&lt; Custom event data */
    SDL_TouchFingerEvent tfinger;           /**&lt; Touch finger event data */
    SDL_PinchFingerEvent pinch;             /**&lt; Pinch event data */
    SDL_PenProximityEvent pproximity;       /**&lt; Pen proximity event data */
    SDL_PenTouchEvent ptouch;               /**&lt; Pen tip touching event data */
    SDL_PenMotionEvent pmotion;             /**&lt; Pen motion event data */
    SDL_PenButtonEvent pbutton;             /**&lt; Pen button event data */
    SDL_PenAxisEvent paxis;                 /**&lt; Pen axis event data */
    SDL_RenderEvent render;                 /**&lt; Render event data */
    SDL_DropEvent drop;                     /**&lt; Drag and drop event data */
    SDL_ClipboardEvent clipboard;           /**&lt; Clipboard event data */
    /* This is necessary for ABI compatibility between Visual C++ and GCC.
       Visual C++ will respect the push pack pragma and use 52 bytes (size of
       SDL_TextEditingEvent, the largest structure for 32-bit and 64-bit
       architectures) for this union, and GCC will use the alignment of the
       largest datatype within the union, which is 8 bytes on 64-bit
       architectures.
       So... we'll add padding to force the size to be the same for both.
       On architectures where pointers are 16 bytes, this needs rounding up to
       the next multiple of 16, 64, and on architectures where pointers are
       even larger the size of SDL_UserEvent will dominate as being 3 pointers.
    */
    Uint8 padding[128];
} SDL_Event;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>SDL_Event</b> structure is the core of all event handling in SDL. <b>SDL_Event</b> is a union of all event structures used in SDL.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
