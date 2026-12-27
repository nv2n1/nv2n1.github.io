---
title: "SDL_GamepadBinding(3)"
name: "sdl_gamepadbinding"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_gamepadbinding/"
description: "SDL_GamepadBinding – A mapping between one joystick input to a gamepad control."
---

<p>SDL_GamepadBinding – A mapping between one joystick input to a gamepad control.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_gamepad.h&gt;
typedef struct SDL_GamepadBinding
{
    SDL_GamepadBindingType input_type;
    union
    {
        int button;
        struct
        {
            int axis;
            int axis_min;
            int axis_max;
        } axis;
        struct
        {
            int hat;
            int hat_mask;
        } hat;
    } input;
    SDL_GamepadBindingType output_type;
    union
    {
        SDL_GamepadButton button;
        struct
        {
            SDL_GamepadAxis axis;
            int axis_min;
            int axis_max;
        } axis;
    } output;
} SDL_GamepadBinding;</code></pre><h2>DESCRIPTION</h2>
<p>A gamepad has a collection of several bindings, to say, for example, when joystick button number 5 is pressed, that should be treated like the gamepad's &quot;start&quot; button.</p>
<p>SDL has these bindings built-in for many popular controllers, and can add more with a simple text string. Those strings are parsed into a collection of these structs to make it easier to operate on the data.</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_GetGamepadBindings</b>(3)</p>
