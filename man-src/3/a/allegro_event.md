---
title: "ALLEGRO_EVENT(3)"
name: "allegro_event"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_event/"
description: "ALLEGRO_EVENT – Allegro 5 API"
---

<p>ALLEGRO_EVENT – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
typedef union ALLEGRO_EVENT ALLEGRO_EVENT;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>An ALLEGRO_EVENT is a union of all builtin event structures, i.e. it is an object large enough to hold the data of any event type. All events have the following fields in common:</p>
<dl> 
<dt>type (ALLEGRO_EVENT_TYPE)</dt> 
<dd>Indicates the type of event.</dd> 
<dt>any.source (ALLEGRO_EVENT_SOURCE *)</dt> 
<dd>The event source which generated the event.</dd> 
<dt>any.timestamp (double)</dt> 
<dd>When the event was generated.</dd>
</dl>
<p>By examining the type field you can then access type-specific fields. The any.source field tells you which event source generated that particular event. The any.timestamp field tells you when the event was generated. The time is referenced to the same starting point as al_get_time(3alleg5).</p>
<p>Each event is of one of the following types, with the usable fields given.</p> <h3>ALLEGRO_EVENT_JOYSTICK_AXIS</h3>
<p>A joystick axis value changed.</p>
<dl> 
<dt>joystick.id (ALLEGRO_JOYSTICK *)</dt> 
<dd>The joystick which generated the event. This is not the same as the event source joystick.source.</dd> 
<dt>joystick.stick (int)</dt> 
<dd>The stick number, counting from zero. Axes on a joystick are grouped into “sticks”.</dd> 
<dt>joystick.axis (int)</dt> 
<dd>The axis number on the stick, counting from zero.</dd> 
<dt>joystick.pos (float)</dt> 
<dd>The axis position, from -1.0 to +1.0.</dd>
</dl> <h3>ALLEGRO_EVENT_JOYSTICK_BUTTON_DOWN</h3>
<p>A joystick button was pressed.</p>
<dl> 
<dt>joystick.id (ALLEGRO_JOYSTICK *)</dt> 
<dd>The joystick which generated the event.</dd> 
<dt>joystick.button (int)</dt> 
<dd>The button which was pressed, counting from zero.</dd>
</dl> <h3>ALLEGRO_EVENT_JOYSTICK_BUTTON_UP</h3>
<p>A joystick button was released.</p>
<dl> 
<dt>joystick.id (ALLEGRO_JOYSTICK *)</dt> 
<dd>The joystick which generated the event.</dd> 
<dt>joystick.button (int)</dt> 
<dd>The button which was released, counting from zero.</dd>
</dl> <h3>ALLEGRO_EVENT_JOYSTICK_CONFIGURATION</h3>
<p>A joystick was plugged in or unplugged. See al_reconfigure_joysticks(3alleg5) for details.</p> <h3>ALLEGRO_EVENT_KEY_DOWN</h3>
<p>A keyboard key was pressed.</p>
<dl> 
<dt>keyboard.keycode (int)</dt> 
<dd>The code corresponding to the physical key which was pressed. See the [Key codes] section for the list of ALLEGRO_KEY_* constants.</dd> 
<dt>keyboard.display (ALLEGRO_DISPLAY *)</dt> 
<dd>The display which had keyboard focus when the event occurred.</dd>
</dl> <p><i>Note:</i> this event is about the physical keys being pressed on the keyboard. Look for ALLEGRO_EVENT_KEY_CHAR events for character input.</p> <h3>ALLEGRO_EVENT_KEY_UP</h3>
<p>A keyboard key was released.</p>
<dl> 
<dt>keyboard.keycode (int)</dt> 
<dd>The code corresponding to the physical key which was released. See the [Key codes] section for the list of ALLEGRO_KEY_* constants.</dd> 
<dt>keyboard.display (ALLEGRO_DISPLAY *)</dt> 
<dd>The display which had keyboard focus when the event occurred.</dd>
</dl> <h3>ALLEGRO_EVENT_KEY_CHAR</h3>
<p>A character was typed on the keyboard, or a character was auto-repeated.</p>
<dl> 
<dt>keyboard.keycode (int)</dt> 
<dd>The code corresponding to the physical key which was last pressed. See the [Key codes] section for the list of ALLEGRO_KEY_* constants.</dd> 
<dt>keyboard.unichar (int)</dt> 
<dd>A Unicode code point (character). This <i>may</i> be zero or negative if the event was generated for a non-visible “character”, such as an arrow or Function key. In that case you can act upon the keycode field.</dd>
</dl> <p>Some special keys will set the unichar field to their standard ASCII values: Tab=9, Return=13, Escape=27. In addition if you press the Control key together with A to Z the unichar field will have the values 1 to 26. For example Ctrl-A will set unichar to 1 and Ctrl-H will set it to 8.</p>
<p>As of Allegro 5.0.2 there are some inconsistencies in the treatment of Backspace (8 or 127) and Delete (127 or 0) keys on different platforms. These can be worked around by checking the keycode field.</p> <dl> 
<dt>keyboard.modifiers (unsigned)</dt> 
<dd>This is a bitfield of the modifier keys which were pressed when the event occurred. See “Keyboard modifier flags” for the constants.</dd> 
<dt>keyboard.repeat (bool)</dt> 
<dd>Indicates if this is a repeated character.</dd> 
<dt>keyboard.display (ALLEGRO_DISPLAY *)</dt> 
<dd>The display which had keyboard focus when the event occurred.</dd>
</dl> <p><i>Note</i>: in many input methods, characters are <i>not</i> entered one-for-one with physical key presses. Multiple key presses can combine to generate a single character, e.g. apostrophe + e may produce `é'. Fewer key presses can also generate more characters, e.g. macro sequences expanding to common phrases.</p> <h3>ALLEGRO_EVENT_MOUSE_AXES</h3>
<p>One or more mouse axis values changed.</p>
<dl> 
<dt>mouse.x (int)</dt> 
<dd>x-coordinate</dd> 
<dt>mouse.y (int)</dt> 
<dd>y-coordinate</dd> 
<dt>mouse.z (int)</dt> 
<dd>z-coordinate. This usually means the vertical axis of a mouse wheel, where up is positive and down is negative.</dd> 
<dt>mouse.w (int)</dt> 
<dd>w-coordinate. This usually means the horizontal axis of a mouse wheel.</dd> 
<dt>mouse.dx (int)</dt> 
<dd>Change in the x-coordinate value since the previous ALLEGRO_EVENT_MOUSE_AXES event.</dd> 
<dt>mouse.dy (int)</dt> 
<dd>Change in the y-coordinate value since the previous ALLEGRO_EVENT_MOUSE_AXES event.</dd> 
<dt>mouse.dz (int)</dt> 
<dd>Change in the z-coordinate value since the previous ALLEGRO_EVENT_MOUSE_AXES event.</dd> 
<dt>mouse.dw (int)</dt> 
<dd>Change in the w-coordinate value since the previous ALLEGRO_EVENT_MOUSE_AXES event.</dd> 
<dt>mouse.pressure (float)</dt> 
<dd>Pressure, ranging from 0.0 to 1.0.</dd> 
<dt>mouse.display (ALLEGRO_DISPLAY *)</dt> 
<dd>The display which had mouse focus.</dd>
</dl> <p><i>Note:</i> Calling al_set_mouse_xy(3alleg5) also will result in a change of axis values, but such a change is reported with ALLEGRO_EVENT_MOUSE_WARPED(3alleg5) events instead which are identical except for their type.</p> <p><i>Note:</i> currently mouse.display may be NULL if an event is generated in response to al_set_mouse_axis(3alleg5).</p> <h3>ALLEGRO_EVENT_MOUSE_BUTTON_DOWN</h3>
<p>A mouse button was pressed.</p>
<dl> 
<dt>mouse.x (int)</dt> 
<dd>x-coordinate</dd> 
<dt>mouse.y (int)</dt> 
<dd>y-coordinate</dd> 
<dt>mouse.z (int)</dt> 
<dd>z-coordinate</dd> 
<dt>mouse.w (int)</dt> 
<dd>w-coordinate</dd> 
<dt>mouse.button (unsigned)</dt> 
<dd>The mouse button which was pressed, numbering from 1. As a convenience, the constants ALLEGRO_MOUSE_BUTTON_LEFT, ALLEGRO_MOUSE_BUTTON_RIGHT, ALLEGRO_MOUSE_BUTTON_MIDDLE are provided. However, depending on the hardware there may be more or fewer mouse buttons. You can check al_get_mouse_num_buttons(3alleg5) if you want to be sure.</dd> 
<dt>mouse.pressure (float)</dt> 
<dd>Pressure, ranging from 0.0 to 1.0.</dd> 
<dt>mouse.display (ALLEGRO_DISPLAY *)</dt> 
<dd>The display which had mouse focus.</dd>
</dl> <h3>ALLEGRO_EVENT_MOUSE_BUTTON_UP</h3>
<p>A mouse button was released.</p>
<dl> 
<dt>mouse.x (int)</dt> 
<dd>x-coordinate</dd> 
<dt>mouse.y (int)</dt> 
<dd>y-coordinate</dd> 
<dt>mouse.z (int)</dt> 
<dd>z-coordinate</dd> 
<dt>mouse.w (int)</dt> 
<dd>w-coordinate</dd> 
<dt>mouse.button (unsigned)</dt> 
<dd>The mouse button which was released, numbering from 1. As a convenience, the constants ALLEGRO_MOUSE_BUTTON_LEFT, ALLEGRO_MOUSE_BUTTON_RIGHT, ALLEGRO_MOUSE_BUTTON_MIDDLE are provided. However, depending on the hardware there may be more or fewer mouse buttons. You can check al_get_mouse_num_buttons(3alleg5) if you want to be sure.</dd> 
<dt>mouse.pressure (float)</dt> 
<dd>Pressure, ranging from 0.0 to 1.0.</dd> 
<dt>mouse.display (ALLEGRO_DISPLAY *)</dt> 
<dd>The display which had mouse focus.</dd>
</dl> <h3>ALLEGRO_EVENT_MOUSE_WARPED</h3>
<p>al_set_mouse_xy(3alleg5) was called to move the mouse. This event is identical to ALLEGRO_EVENT_MOUSE_AXES otherwise.</p> <h3>ALLEGRO_EVENT_MOUSE_ENTER_DISPLAY</h3>
<p>The mouse cursor entered a window opened by the program.</p>
<dl> 
<dt>mouse.x (int)</dt> 
<dd>x-coordinate</dd> 
<dt>mouse.y (int)</dt> 
<dd>y-coordinate</dd> 
<dt>mouse.z (int)</dt> 
<dd>z-coordinate</dd> 
<dt>mouse.w (int)</dt> 
<dd>w-coordinate</dd> 
<dt>mouse.display (ALLEGRO_DISPLAY *)</dt> 
<dd>The display which had mouse focus.</dd>
</dl> <h3>ALLEGRO_EVENT_MOUSE_LEAVE_DISPLAY</h3>
<p>The mouse cursor left the boundaries of a window opened by the program.</p>
<dl> 
<dt>mouse.x (int)</dt> 
<dd>x-coordinate</dd> 
<dt>mouse.y (int)</dt> 
<dd>y-coordinate</dd> 
<dt>mouse.z (int)</dt> 
<dd>z-coordinate</dd> 
<dt>mouse.w (int)</dt> 
<dd>w-coordinate</dd> 
<dt>mouse.display (ALLEGRO_DISPLAY *)</dt> 
<dd>The display which had mouse focus.</dd>
</dl> <h3>ALLEGRO_EVENT_TOUCH_BEGIN</h3>
<p>The touch input device registered a new touch.</p>
<dl> 
<dt>touch.display (ALLEGRO_DISPLAY)</dt> 
<dd>The display which was touched.</dd> 
<dt>touch.id (int)</dt> 
<dd>An identifier for this touch. If supported by the device it will stay the same for events from the same finger until the touch ends.</dd> 
<dt>touch.x (float)</dt> 
<dd>The x coordinate of the touch in pixels.</dd> 
<dt>touch.y (float)</dt> 
<dd>The y coordinate of the touch in pixels.</dd> 
<dt>touch.dx (float)</dt> 
<dd>Movement speed in pixels in x direction.</dd> 
<dt>touch.dy (float)</dt> 
<dd>Movement speed in pixels in y direction.</dd> 
<dt>touch.primary (bool)</dt> 
<dd>Whether this is the only/first touch or an additional touch.</dd>
</dl> <h2>SINCE</h2>
<p>5.1.0</p> <h3>ALLEGRO_EVENT_TOUCH_END</h3>
<p>A touch ended.</p>
<p>Has the same fields as ALLEGRO_EVENT_TOUCH_BEGIN(3alleg5).</p> <h2>SINCE</h2>
<p>5.1.0</p> <h3>ALLEGRO_EVENT_TOUCH_MOVE</h3>
<p>The position of a touch changed.</p>
<p>Has the same fields as ALLEGRO_EVENT_TOUCH_BEGIN(3alleg5).</p> <h2>SINCE</h2>
<p>5.1.0</p> <h3>ALLEGRO_EVENT_TOUCH_CANCEL</h3>
<p>A touch was cancelled. This is device specific but could for example mean that a finger moved off the border of the device or moved so fast that it could not be tracked any longer.</p>
<p>Has the same fields as ALLEGRO_EVENT_TOUCH_BEGIN(3alleg5).</p> <h2>SINCE</h2>
<p>5.1.0</p> <h3>ALLEGRO_EVENT_TIMER</h3>
<p>A [timer]ALLEGRO_TIMER(3alleg5) counter incremented.</p>
<dl> 
<dt>timer.source (ALLEGRO_TIMER *)</dt> 
<dd>The timer which generated the event.</dd> 
<dt>timer.count (int64_t)</dt> 
<dd>The timer count value.</dd>
</dl> <h3>ALLEGRO_EVENT_DISPLAY_EXPOSE</h3>
<p>The display (or a portion thereof) has become visible.</p>
<dl> 
<dt>display.source (ALLEGRO_DISPLAY *)</dt> 
<dd>The display which was exposed.</dd> 
<dt>display.x (int)</dt> 
<dd>The X position of the top-left corner of the rectangle which was exposed.</dd> 
<dt>display.y (int)</dt> 
<dd>The Y position of the top-left corner of the rectangle which was exposed.</dd> 
<dt>display.width (int)</dt> 
<dd>The width of the rectangle which was exposed.</dd> 
<dt>display.height (int)</dt> 
<dd>The height of the rectangle which was exposed.</dd>
</dl> <p><i>Note:</i> The display needs to be created with ALLEGRO_GENERATE_EXPOSE_EVENTS flag for these events to be generated.</p> <h3>ALLEGRO_EVENT_DISPLAY_RESIZE</h3>
<p>The window has been resized.</p>
<dl> 
<dt>display.source (ALLEGRO_DISPLAY *)</dt> 
<dd>The display which was resized.</dd> 
<dt>display.x (int)</dt> 
<dd>The X position of the top-left corner of the display.</dd> 
<dt>display.y (int)</dt> 
<dd>The Y position of the top-left corner of the display.</dd> 
<dt>display.width (int)</dt> 
<dd>The new width of the display.</dd> 
<dt>display.height (int)</dt> 
<dd>The new height of the display.</dd>
</dl>
<p>You should normally respond to these events by calling al_acknowledge_resize(3alleg5). Note that further resize events may be generated by the time you process the event, so these fields may hold outdated information.</p> <h3>ALLEGRO_EVENT_DISPLAY_CLOSE</h3>
<p>The close button of the window has been pressed.</p>
<dl> 
<dt>display.source (ALLEGRO_DISPLAY *)</dt> 
<dd>The display which was closed.</dd>
</dl> <h3>ALLEGRO_EVENT_DISPLAY_LOST</h3>
<p>When using Direct3D, displays can enter a “lost” state. In that state, drawing calls are ignored, and upon entering the state, bitmap’s pixel data can become undefined. Allegro does its best to preserve the correct contents of bitmaps (see the ALLEGRO_NO_PRESERVE_TEXTURE flag) and restore them when the device is “found” (see ALLEGRO_EVENT_DISPLAY_FOUND(3alleg5)). However, this is not 100% fool proof (see discussion in al_create_bitmap(3alleg5)’s documentation).</p> <p><i>Note:</i> This event merely means that the display was lost, that is, DirectX suddenly lost the contents of all video bitmaps. In particular, you can keep calling drawing functions – they just most likely won’t do anything. If Allegro’s restoration of the bitmaps works well for you then no further action is required when you receive this event.</p> <dl> 
<dt>display.source (ALLEGRO_DISPLAY *)</dt> 
<dd>The display which was lost.</dd>
</dl> <h3>ALLEGRO_EVENT_DISPLAY_FOUND</h3>
<p>Generated when a lost device is restored to operating state. See ALLEGRO_EVENT_DISPLAY_LOST(3alleg5).</p>
<dl> 
<dt>display.source (ALLEGRO_DISPLAY *)</dt> 
<dd>The display which was found.</dd>
</dl> <h3>ALLEGRO_EVENT_DISPLAY_SWITCH_OUT</h3>
<p>The window is no longer active, that is the user might have clicked into another window or “tabbed” away. In response to this event you might want to call al_clear_keyboard_state(3alleg5) (possibly passing display.source as its argument) in order to prevent Allegro’s keyboard state from getting out of sync.</p>
<dl> 
<dt>display.source (ALLEGRO_DISPLAY *)</dt> 
<dd>The display which was switched out of.</dd>
</dl> <h3>ALLEGRO_EVENT_DISPLAY_SWITCH_IN</h3>
<p>The window is the active one again.</p>
<dl> 
<dt>display.source (ALLEGRO_DISPLAY *)</dt> 
<dd>The display which was switched into.</dd>
</dl> <h3>ALLEGRO_EVENT_DISPLAY_ORIENTATION</h3>
<p>Generated when the rotation or orientation of a display changes.</p>
<dl> 
<dt>display.source (ALLEGRO_DISPLAY *)</dt> 
<dd>The display which generated the event.</dd> 
<dt>event.display.orientation</dt> 
<dd>Contains one of the following values:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>ALLEGRO_DISPLAY_ORIENTATION_0_DEGREES</dd> 
<dt>•</dt> 
<dd>ALLEGRO_DISPLAY_ORIENTATION_90_DEGREES</dd> 
<dt>•</dt> 
<dd>ALLEGRO_DISPLAY_ORIENTATION_180_DEGREES</dd> 
<dt>•</dt> 
<dd>ALLEGRO_DISPLAY_ORIENTATION_270_DEGREES</dd> 
<dt>•</dt> 
<dd>ALLEGRO_DISPLAY_ORIENTATION_FACE_UP</dd> 
<dt>•</dt> 
<dd>ALLEGRO_DISPLAY_ORIENTATION_FACE_DOWN</dd>
</dl> <h3>ALLEGRO_EVENT_DISPLAY_HALT_DRAWING</h3>
<p>When a display receives this event it should stop doing any drawing and then call al_acknowledge_drawing_halt(3alleg5) immediately.</p>
<p>This is currently only relevant for Android and iOS. It will be sent when the application is switched to background mode, in addition to ALLEGRO_EVENT_DISPLAY_SWITCH_OUT(3alleg5). The latter may also be sent in situations where the application is not active but still should continue drawing, for example when a popup is displayed in front of it.</p> <p><i>Note:</i> This event means that the next time you call a drawing function, your program will crash. So you <i>must</i> stop drawing and you <i>must</i> immediately reply with al_acknowledge_drawing_halt(3alleg5). Allegro sends this event because it cannot handle this automatically. Your program might be doing the drawing in a different thread from the event handling, in which case the drawing thread needs to be signaled to stop drawing before acknowledging this event.</p> <p><i>Note:</i> Mobile devices usually never quit an application, so to prevent the battery from draining while your application is halted it can be a good idea to call al_stop_timer(3alleg5) on all your timers, otherwise they will keep generating events. If you are using audio, you can also stop all audio voices (or pass NULL to al_set_default_voice(3alleg5) if you use the default mixer), otherwise Allegro will keep streaming silence to the voice even if the stream or mixer are stopped or detached.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_EVENT_DISPLAY_RESUME_DRAWING(3alleg5)</p> <h3>ALLEGRO_EVENT_DISPLAY_RESUME_DRAWING</h3>
<p>When a display receives this event, it may resume drawing again, and it must call al_acknowledge_drawing_resume(3alleg5) immediately.</p>
<p>This is currently only relevant for Android and iOS. The event will be sent when an application returns from background mode and is allowed to draw to the display again, in addition to ALLEGRO_EVENT_DISPLAY_SWITCH_IN(3alleg5). The latter event may also be sent in a situation where the application is already active, for example when a popup in front of it closes.</p> <p><i>Note:</i> Unlike ALLEGRO_EVENT_DISPLAY_FOUND(3alleg5) it is not necessary to reload any bitmaps when you receive this event.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_EVENT_DISPLAY_HALT_DRAWING(3alleg5)</p> <h3>ALLEGRO_EVENT_DISPLAY_CONNECTED</h3>
<p>This event is sent when a physical display is connected to the device Allegro runs on. Currently, on most platforms, Allegro supports only a single physical display. However, on iOS, a secondary physical display is supported.</p>
<dl> 
<dt>display.source (ALLEGRO_DISPLAY *)</dt> 
<dd>The display which was connected.</dd>
</dl> <h2>SINCE</h2>
<p>5.1.1</p> <h3>ALLEGRO_EVENT_DISPLAY_DISCONNECTED</h3>
<p>This event is sent when a physical display is disconnected from the device Allegro runs on. Currently, on most platforms, Allegro supports only a single physical display. However, on iOS, a secondary physical display is supported.</p>
<dl> 
<dt>display.source (ALLEGRO_DISPLAY *)</dt> 
<dd>The display which was disconnected.</dd>
</dl> <h3>ALLEGRO_EVENT_DROP</h3>
<p>If a display is created with the ALLEGRO_DRAG_AND_DROP flag it will generate ALLEGRO_EVENT_DROP events when files or text are dropped over the display.</p>
<dl> 
<dt>drop.x (int)</dt> 
<dd>X coordinate that something is being dragged to</dd> 
<dt>drop.y (int)</dt> 
<dd>Y coordinate that something is being dragged to</dd> 
<dt>drop.text (char *)</dt> 
<dd>the filename or text that was dropped - this will be NULL while the item is being dragged and only set at the final drop.</dd>
</dl> <p><i>Note</i>: if the <i>text</i> field is not NULL ownership transfers to the event receiver and it must eventually be freed with al_free.</p> <dl> 
<dt>drop.is_file (bool)</dt> 
<dd>if text is not NULL whether the text is a filename or just plain text.</dd> 
<dt>drop.row (int)</dt> 
<dd>if there is multiple files or multiple rows of text this will number them, starting with 0.</dd> 
<dt>drop.is_complete (bool)</dt> 
<dd>indicates that this event will be the last one sent for the drag&amp;drop action. If <i>is_complete</i> is set before receiving an event where <i>text</i> was not NULL it means the user aborted the drag&amp;drop.</dd>
</dl> <h2>SINCE</h2>
<p>5.2.9</p> <p><i>[Unstable API]:</i> This is an experimental feature and currently only works for the X11 backend.</p>
