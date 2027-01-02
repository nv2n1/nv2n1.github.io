---
title: "SDL::Event(3)"
name: "sdl-event"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-event/"
description: "SDL::Event – General event structure"
---

<p>SDL::Event – General event structure</p> <h3>CATEGORY</h3>
<p>Core, Events, Structure</p> <h2>SYNOPSIS</h2>
<pre><code> use SDL::Event;  # for the event object itself
 use SDL::Events; # functions for event queue handling
 
 SDL::init(SDL_INIT_VIDEO);
 my $event = SDL::Event-&gt;new();
 
 while(1)
 {
     SDL::Events::pump_events();
     if(SDL::Events::poll_event($event))
     {
        if($event-&gt;type == SDL_MOUSEBUTTONDOWN)
        {
            # now you can handle the details
            $event-&gt;button_which;
            $event-&gt;button_button;
            $event-&gt;button_x;
            $event-&gt;button_y;
        }
        
        last if $event-&gt;type == SDL_QUIT;
     }
     # your screen drawing code will be here
 }</code></pre><h2>DESCRIPTION</h2>
<p>Event handling allows your application to receive input from the user. Event handling is initalised (along with video) with a call to:</p>
<p>&quot;SDL::init(SDL_INIT_VIDEO);&quot;</p>
<p>Internally, SDL stores all the events waiting to be handled in an event queue. Using functions like SDL::Events::poll_event(), &quot;SDL::Events::peep_events&quot; and SDL::Events::wait_event() you can observe and handle waiting input events.</p>
<p>The key to event handling in SDL is the &quot;SDL::Event&quot; union. The event queue itself is composed of a series of &quot;SDL::Event&quot; unions, one for each waiting event. &quot;SDL::Event&quot; unions are read from the queue with the SDL::Events::poll_event() function and it is then up to the application to process the information stored with them.</p> <h2>METHODS</h2> <h3>new</h3>
<p>&quot;new&quot; creates an empty event-object, which can be used store information. Either by calling poll_event($event) that transfers one event from the queue into our object or by setting all the needed data manually in order to push the event to the queue.</p>

<pre> use SDL::Event;
 my $event = SDL::Event-&gt;new();
</pre> <h3>type</h3>
<p>SDL::Event is a union of all event structures used in SDL, using it is a simple matter of knowing which union member relates to which event &quot;type&quot;.</p>

<pre> print 'heureka' if $event-&gt;type == SDL_MOUSEBUTTONDOWN;
</pre>
<p>Available type constants:</p>
<ul> <li>SDL_ACTIVEEVENT - Application visibility event structure</li> <li>SDL_KEYDOWN - Keyboard event structure</li> <li>SDL_KEYUP - Keyboard event structure</li> <li>SDL_MOUSEMOTION - Mouse motion event structure</li> <li>SDL_MOUSEBUTTONDOWN - Mouse button event structure</li> <li>SDL_MOUSEBUTTONUP - Mouse button event structure</li> <li>SDL_JOYAXISMOTION - Joystick axis motion event structure</li> <li>SDL_JOYBALLMOTION - Joystick trackball motion event structure</li> <li>SDL_JOYHATMOTION - Joystick hat position change event structure</li> <li>SDL_JOYBUTTONDOWN - Joystick button event structure</li> <li>SDL_JOYBUTTONUP - Joystick button event structure</li> <li>SDL_VIDEORESIZE - Window resize event structure</li> <li>SDL_VIDEOEXPOSE - Window expose event</li> <li>SDL_QUIT - Quit requested event</li> <li>SDL_USEREVENT - A user-defined event type</li> <li>SDL_SYSWMEVENT - Platform-dependent window manager event.</li>
</ul>
<p>Event types are grouped by masks. SDL_EVENTMASK($type) will return the proper mask for the given &quot;type&quot;.</p>
<p>Available event mask constants:</p>
<ul> <li>SDL_ACTIVEEVENTMASK</li> <li>SDL_KEYDOWNMASK</li> <li>SDL_KEYUPMASK</li> <li>SDL_KEYEVENTMASK</li> <li>SDL_MOUSEMOTIONMASK</li> <li>SDL_MOUSEBUTTONDOWNMASK</li> <li>SDL_MOUSEBUTTONUPMASK</li> <li>SDL_MOUSEEVENTMASK</li> <li>SDL_JOYAXISMOTIONMASK</li> <li>SDL_JOYBALLMOTIONMASK</li> <li>SDL_JOYHATMOTIONMASK</li> <li>SDL_JOYBUTTONDOWNMASK</li> <li>SDL_JOYBUTTONUPMASK</li> <li>SDL_JOYEVENTMASK</li> <li>SDL_VIDEORESIZEMASK</li> <li>SDL_VIDEOEXPOSEMASK</li> <li>SDL_QUITMASK</li> <li>SDL_SYSWMEVENTMASK</li>
</ul>
<p>This way you can check if a given &quot;type&quot; matches a mask:</p>

<pre> (SDL_EVENTMASK(SDL_JOYBUTTONDOWN)   &amp; SDL_MOUSEEVENTMASK) # is false
 (SDL_EVENTMASK(SDL_MOUSEBUTTONDOWN) &amp; SDL_MOUSEEVENTMASK) # is true
 (SDL_EVENTMASK(SDL_MOUSEBUTTONUP)   &amp; SDL_MOUSEEVENTMASK) # is true
 (SDL_EVENTMASK(SDL_MOUSEMOTION)     &amp; SDL_MOUSEEVENTMASK) # is true
 
 # and also true is:
 
 (SDL_MOUSEEVENTMASK == SDL_EVENTMASK(SDL_MOUSEBUTTONDOWN) 
                      | SDL_EVENTMASK(SDL_MOUSEBUTTONUP) 
                      | SDL_EVENTMASK(SDL_MOUSEMOTION))
</pre> <h3>Application visibility events</h3>
<p>&quot;active&quot; is used when an event of type &quot;SDL_ACTIVEEVENT&quot; is reported.</p>
<p>When the mouse leaves or enters the window area a &quot;SDL_APPMOUSEFOCUS&quot; type activation event occurs, if the mouse entered the window then <b>gain</b> will be 1, otherwise <b>gain</b> will be 0.</p>
<p>A &quot;SDL_APPINPUTFOCUS&quot; type activation event occurs when the application loses or gains keyboard focus. This usually occurs when another application is made active.</p>
<p>Finally, a &quot;SDL_APPACTIVE&quot; type event occurs when the application is either minimised/iconified (<b>gain</b>=0) or restored.</p>
<p>A single event can have multiple values set in <b>state</b>.</p>
<p><b>Note:</b> This event does not occur when an application window is first created.</p>
<p>A new ActiveEvent (to fake focus loss) will be created like this:</p>

<pre> my $event = SDL::Event-&gt;new();
    $event-&gt;type(SDL_ACTIVEEVENT);
    $event-&gt;active_gain(0);
    $event-&gt;active_state(SDL_APPMOUSEFOCUS);
 # I think this is wrong, -&gt;active_type() should get SDL_APPMOUSEFOCUS, but what state gets?
</pre>
<p><i>active_gain</i></p>
<p>See &quot;active&quot;. 0 if the event is a loss or 1 if it is a gain.</p>
<p><i>active_state</i></p>
<p>A bitmask of the following values: SDL_APPMOUSEFOCUS if mouse focus was gained or lost, SDL_APPINPUTFOCUS if input focus was gained or lost, and SDL_APPACTIVE if the application was iconified (gain=0) or restored(gain=1).</p> <h3>Keyboard events</h3>
<p>&quot;key&quot; is used when an event of type &quot;SDL_KEYDOWN&quot; or &quot;SDL_KEYUP&quot; is reported.</p>
<p>The type and state actually report the same information, they just use different values to do it. A keyboard event generally occurs when a key is released (&quot;type=SDL_KEYUP&quot; or &quot;key_state=SDL_RELEASED&quot;) and when a key is pressed (&quot;type=SDL_KEYDOWN&quot; or &quot;key_state=SDL_PRESSED&quot;).</p>
<p>The &quot;SDLK_CAPSLOCK&quot; and &quot;SDLK_NUMLOCK&quot; keys are special cases and report an &quot;SDL_KEYDOWN&quot; when first pressed, then an &quot;SDL_RELEASED&quot; when released and pressed again. For these keys &quot;KEYUP&quot; and &quot;KEYDOWN&quot; events are therefore analogous to the state of the caps lock and num lock LEDs rather than the keys themselves. These special cases are required for compatibility with Sun workstations.</p>
<p><b>Note:</b> Repeating &quot;SDL_KEYDOWN&quot; events will occur if key repeat is enabled (see SDL::Events::enable_key_repeat).</p>
<p><i>key_state</i></p>
<p>&quot;SDL_PRESSED&quot; or &quot;SDL_RELEASED&quot;</p>
<p><i>key_scancode</i></p>
<p>The &quot;scancode&quot; field should generally be left alone, it is the hardware-dependent scancode returned by the keyboard.</p>
<p><i>key_sym</i></p>
<p>The &quot;sym&quot; field is extremely useful. It is the SDL-defined value of the key (see the keysym definitions in SDLKey). This field is very useful when you are checking for certain key presses, like so:</p>

<pre> while(poll_event($event))
 {
     switch($event-&gt;type)
     {
         case SDL_KEYDOWN:
             move_left() if($event-&gt;key_sym == SDLK_LEFT);
             break;
         .
         .
         .
     }
 }
</pre>
<p><i>key_mod</i></p>
<p>&quot;mod&quot; stores the current state of the keyboard modifiers as explained in SDL_GetModState.</p>
<p><i>key_unicode</i></p>
<p>The &quot;unicode&quot; field is only used when UNICODE translation is enabled with SDL::Events::enable_unicode. If &quot;unicode&quot; is non-zero then this is the UNICODE character corresponding to the keypress. If the high 9 bits of the character are 0, then this maps to the equivalent ASCII character:</p>

<pre> my $char;
 if(($event-&gt;key_unicode &amp; 0xFF80) == 0)
 {
     $char = $event-&gt;key_unicode &amp; 0x7F;
 }
 else
 {
     print(&quot;An International Character.\n&quot;);
 }
</pre>
<p>UNICODE translation does create a slight overhead so don't enable it unless its needed.</p>
<p>NOTE: Key release events (SDL_KEYUP) won't necessarily (ever?) contain unicode information. See &lt;http://lists.libsdl.org/pipermail/sdl-libsdl.org/2005-January/048355.html&gt;</p> <h3>Mouse motion events</h3>
<p>Simply put, a SDL_MOUSEMOTION type event occurs when a user moves the mouse within the application window or when SDL_WarpMouse is called. Both the absolute (&quot;motion_x&quot; and &quot;motion_y&quot;) and relative (&quot;motion_xrel&quot; and &quot;motion_yrel&quot;) coordinates are reported along with the current button states (&quot;motion_state&quot;).</p>
<p><i>motion_state</i></p>
<p>The button state can be interpreted using the &quot;SDL_BUTTON&quot; macro (see SDL::Events::get_mouse_state).</p>
<p><i>motion_x, motion_y</i></p>
<p>The X/Y coordinates of the mouse</p>
<p><i>motion_xrel, motion_yrel</i></p>
<p>Relative motion in the X/Y direction.</p>
<p>If the cursor is hidden (<b>SDL_ShowCursor</b>(0)) and the input is grabbed (SDL_WM_GrabInput(SDL_GRAB_ON)), then the mouse will give relative motion events even when the cursor reaches the edge of the screen. This is currently only implemented on Windows and Linux/Unix-alikes.</p> <h3>Mouse button events</h3>
<p>When a mouse button press or release is detected, the number of the button pressed (from 1 to 255, with 1 usually being the left button and 2 the right) is placed into &quot;button_button&quot;. The position of the mouse when this event occurred is stored in the &quot;button_x&quot; and the &quot;button_y&quot; fields. Like a keyboard event, information on whether the event was a press or a release event is stored in both the &quot;button_type&quot; and &quot;button_state&quot; fields, but this should be obvious.</p>
<p>Mouse wheel events are reported as buttons 4 (up) and 5 (down). Two events are generated i.e. you get a &quot;SDL_MOUSEBUTTONDOWN&quot; followed by a &quot;SDL_MOUSEBUTTONUP&quot; event.</p>
<p><i>button_which</i></p>
<p>The input device index</p>
<p><i>button_button</i></p>
<p>The mouse button index (&quot;SDL_BUTTON_LEFT&quot;, &quot;SDL_BUTTON_MIDDLE&quot;, &quot;SDL_BUTTON_RIGHT&quot;, &quot;SDL_BUTTON_WHEELUP&quot;, &quot;SDL_BUTTON_WHEELDOWN&quot;)</p>
<p><i>button_state</i></p>
<p>&quot;SDL_PRESSED&quot; or &quot;SDL_RELEASED&quot;</p>
<p><i>button_x, button_y</i></p>
<p>The X/Y coordinates of the mouse at press/release time</p> <h3>Joystick axis events</h3>
<p>A &quot;SDL_JOYAXISMOTION&quot; event occurs whenever a user moves an axis on the joystick.</p>
<p><i>jaxis_which</i></p>
<p>The field &quot;jaxis_which&quot; is the index of the joystick that reported the event.</p>
<p><i>jaxis_axis</i></p>
<p>The &quot;jaxis_axis&quot; is the index of the axis (for a more detailed explanation see the Joystick section).</p>
<p><i>jaxis_value</i></p>
<p>&quot;jaxis_value&quot; is the current position of the axis (range: -32768 to 32767).</p> <h3>Joystick button events</h3>
<p>A &quot;SDL_JOYBUTTONDOWN&quot; or &quot;SDL_JOYBUTTONUP&quot; event occurs when ever a user presses or releases a button on a joystick.</p>
<p><i>jbutton_which</i></p>
<p>The field &quot;jbutton_which&quot; is the index of the joystick that reported the event.</p>
<p><i>jbutton_button</i></p>
<p>The &quot;jbutton_button&quot; is the index of the button (for a more detailed explanation see the Joystick section).</p>
<p><i>jbutton_state</i></p>
<p>&quot;jbutton_state&quot; is the current state of the button which is either &quot;jbutton_SDL_PRESSED&quot; or &quot;jbutton_SDL_RELEASED&quot;.</p> <h3>Joystick hat events</h3>
<p>A &quot;SDL_JOYHATMOTION&quot; event occurs when ever a user moves a hat on the joystick.</p>
<p><i>jhat_which</i></p>
<p>The field &quot;jhat_which&quot; is the index of the joystick that reported the event.</p>
<p><i>jhat_hat</i></p>
<p>&quot;jhat_hat&quot; is the index of the hat (for a more detailed explanation see the Joystick section).</p>
<p><i>jhat_value</i></p>
<p>&quot;jhat_value&quot; is the current position of the hat. It is a bitwise OR'd combination of the following values (whose meanings should be pretty obvious):</p>
<ul> <li>&quot;SDL_HAT_CENTERED&quot;</li> <li>&quot;SDL_HAT_UP&quot;</li> <li>&quot;SDL_HAT_RIGHT&quot;</li> <li>&quot;SDL_HAT_DOWN&quot;</li> <li>&quot;SDL_HAT_LEFT&quot;</li>
</ul>
<p>The following defines are also provided:</p>
<ul> <li>&quot;SDL_HAT_RIGHTUP&quot;</li> <li>&quot;SDL_HAT_RIGHTDOWN&quot;</li> <li>&quot;SDL_HAT_LEFTUP&quot;</li> <li>&quot;SDL_HAT_LEFTDOWN&quot;</li>
</ul> <h3>Joystick trackball events</h3>
<p>A &quot;SDL_JOYBALLMOTION&quot; event occurs when a user moves a trackball on the joystick.</p>
<p><i>jball_which</i></p>
<p>The field &quot;jball_which&quot; is the index of the joystick that reported the event.</p>
<p><i>jball_ball</i></p>
<p>&quot;jball_ball&quot; is the index of the trackball (for a more detailed explanation see the Joystick section).</p>
<p><i>jball_xrel, jball_yrel</i></p>
<p>Trackballs only return relative motion, this is the change in position on the ball since it was last polled (last cycle of the event loop) and it is stored in &quot;jball_xrel&quot; and &quot;jball_yrel&quot;.</p> <h3>Window resize events</h3>
<p><i>resize_w, resize_h</i></p>
<p>When &quot;SDL_RESIZABLE&quot; is passed as a flag to &quot;SDL_SetVideoMode&quot; the user is allowed to resize the applications window. When the window is resized an &quot;SDL_VIDEORESIZE&quot; is reported, with the new window width and height values stored in the resize structure's &quot;resize_w&quot; and &quot;resize_h&quot;. When an &quot;SDL_VIDEORESIZE&quot; is received the window should be resized to the new dimensions using SDL_SetVideoMode.</p> <h3>Window expose events</h3>
<p>A &quot;VIDEOEXPOSE&quot; event is triggered when the screen has been modified outside of the application, usually by the window manager and needs to be redrawn.</p> <h3>System window manager events</h3>
<p>The system window manager event contains a system-specific information about unknown window manager events. If you enable this event using &quot;SDL_EventState&quot;, it will be generated whenever unhandled events are received from the window manager. This can be used, for example, to implement cut-and-paste in your application.</p>
<p>If you want to obtain system-specific information about the window manager, you can fill in the version member of a SDL_SysWMinfo structure (details can be found in SDL_syswm.h, which must be included) using the <b>SDL_VERSION()</b> macro found in SDL_version.h, and pass it to the function:</p>

<pre> int SDL_GetWMInfo(SDL_SysWMinfo *info);
</pre>
<p>See &lt;http://www.libsdl.org/cgi/docwiki.cgi/SDL_SysWMEvent&gt;</p>
<p><i>syswm_msg</i></p> <h3>User defined events</h3>
<p>This event is unique, it is never created by SDL but only by the user. The event can be pushed onto the event queue using &quot;SDL::Events::push_event&quot;. The contents of the structure members are completely up to the programmer, the only requirement is that type is a value from &quot;SDL_USEREVENT&quot; to &quot;SDL_NUMEVENTS-1&quot; (inclusive)</p>

<pre> my $event = SDL::Event-&gt;new();
    $event-&gt;type ( SDL_USEREVENT + 3 );
    $event-&gt;user_code(10);
    $event-&gt;user_data1('hello event');
 SDL::Events::push_event($event);
</pre>
<p><i>user_code</i></p>
<p>User defined event code (integer).</p>
<p><i>user_data1, user_data2</i></p>
<p>User defined data.</p> <h3>Quit event</h3>
<p>As can be seen, the &quot;SDL_QuitEvent&quot; structure serves no useful purpose. The event itself, on the other hand, is very important. If you filter out or ignore a quit event then it is impossible for the user to close the window. On the other hand, if you do accept a quit event then the application window will be closed, and screen updates will still report success even though the application will no longer be visible.</p>
<p><b>Note</b>: The macro SDL_QuitRequested will return non-zero if a quit event is pending</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p> <h2>SEE ALSO</h2>
<p>perl</p>
