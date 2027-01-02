---
title: "SDL::Events(3)"
name: "sdl-events"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-events/"
description: "SDL::Events – Bindings to the Events Category in SDL API"
---

<p>SDL::Events – Bindings to the Events Category in SDL API</p> <h3>CATEGORY</h3>
<p>Core, Events</p> <h2>SYNOPSIS</h2>
<p>Most likely you just want to know how to get events for you app.</p><pre><code>  use SDL ':init';
  use SDL::Event;
  use SDL::Events ':all';
  SDL::init(SDL_INIT_VIDEO); # Event can only be grabbed in the same thread as this 
  ...
  my $event = SDL::Event-&gt;new(); # notices 'Event' ne 'Events'
  while( 1 )
  {
      SDL::Events::pump_events();
      while(  SDL::Events::poll_event($event) )
      {
          #check by event type
          on_active() if $event-&gt;type == SDL_ACTIVEEVENT; 
          ...
      }
  }</code></pre><h2>CONSTANTS</h2>
<p>The constants are exported by default. You can avoid this by doing:</p>

<pre> use SDL::Events ();
</pre>
<p>and access them directly:</p>

<pre> SDL::Events::SDL_ACTIVEEVENT;
</pre>
<p>or by choosing the export tags below:</p>
<p>Export tag: ':type'</p>

<pre> SDL_ACTIVEEVENT
 SDL_KEYDOWN
 SDL_KEYUP
 SDL_MOUSEMOTION
 SDL_MOUSEBUTTONDOWN
 SDL_MOUSEBUTTONUP
 SDL_JOYAXISMOTION
 SDL_JOYBALLMOTION
 SDL_JOYHATMOTION
 SDL_JOYBUTTONDOWN
 SDL_JOYBUTTONUP
 SDL_QUIT
 SDL_SYSWMEVENT
 SDL_VIDEORESIZE
 SDL_VIDEOEXPOSE
 SDL_USEREVENT
 SDL_NUMEVENTS
</pre>
<p>Export tag: ':mask'</p>

<pre> SDL_EVENTMASK
 SDL_ACTIVEEVENTMASK
 SDL_KEYDOWNMASK
 SDL_KEYUPMASK
 SDL_KEYEVENTMASK
 SDL_MOUSEMOTIONMASK
 SDL_MOUSEBUTTONDOWNMASK
 SDL_MOUSEBUTTONUPMASK
 SDL_MOUSEEVENTMASK
 SDL_JOYAXISMOTIONMASK
 SDL_JOYBALLMOTIONMASK
 SDL_JOYHATMOTIONMASK
 SDL_JOYBUTTONDOWNMASK
 SDL_JOYBUTTONUPMASK
 SDL_JOYEVENTMASK
 SDL_VIDEORESIZEMASK
 SDL_VIDEOEXPOSEMASK
 SDL_QUITMASK
 SDL_SYSWMEVENTMASK
 SDL_ALLEVENTS
</pre>
<p>Export tag: ':action'</p>

<pre> SDL_ADDEVENT
 SDL_PEEKEVENT
 SDL_GETEVENT
</pre>
<p>Export tag: ':state'</p>

<pre> SDL_QUERY
 SDL_IGNORE
 SDL_DISABLE / SDL_ENABLE
 SDL_RELEASED / SDL_PRESSED
</pre>
<p>Export tag: ':hat'</p>

<pre> SDL_HAT_CENTERED
 SDL_HAT_UP / SDL_HAT_RIGHT / SDL_HAT_DOWN / SDL_HAT_LEFT
 SDL_HAT_RIGHTUP / SDL_HAT_RIGHTDOWN / SDL_HAT_LEFTUP / SDL_HAT_LEFTDOWN
</pre>
<p>Export tag: ':app'</p>

<pre> SDL_APPMOUSEFOCUS
 SDL_APPINPUTFOCUS
 SDL_APPACTIVE
</pre>
<p>Export tag: ':button'</p>

<pre> SDL_BUTTON
 SDL_BUTTON_LEFT / SDL_BUTTON_MIDDLE / SDL_BUTTON_RIGHT
 SDL_BUTTON_WHEELUP / SDL_BUTTON_WHEELDOWN
 SDL_BUTTON_X1 / SDL_BUTTON_X2
 SDL_BUTTON_LMASK / SDL_BUTTON_MMASK / SDL_BUTTON_RMASK
 SDL_BUTTON_X1MASK / SDL_BUTTON_X2MASK
</pre>
<p>Export tag: ':keysym'</p>

<pre> SDLK_UNKNOWN
 SDLK_FIRST
 SDLK_BACKSPACE
 SDLK_TAB
 SDLK_CLEAR
 SDLK_RETURN
 SDLK_PAUSE
 SDLK_ESCAPE
 SDLK_SPACE
 SDLK_EXCLAIM
 SDLK_QUOTEDBL
 SDLK_HASH
 SDLK_DOLLAR
 SDLK_AMPERSAND
 SDLK_QUOTE
 SDLK_LEFTPAREN / SDLK_RIGHTPAREN
 SDLK_ASTERISK
 SDLK_PLUS / SDLK_MINUS
 SDLK_COMMA
 SDLK_PERIOD
 SDLK_0 .. SDLK_9
 SDLK_COLON
 SDLK_SEMICOLON
 SDLK_LESS / SDLK_GREATER
 SDLK_EQUALS
 SDLK_QUESTION
 SDLK_AT
 SDLK_LEFTBRACKET / SDLK_RIGHTBRACKET
 SDLK_SLASH / SDLK_BACKSLASH
 SDLK_CARET
 SDLK_UNDERSCORE
 SDLK_BACKQUOTE
 SDLK_a .. SDLK_z
 SDLK_DELETE
 SDLK_WORLD_0 .. SDLK_WORLD_95
 SDLK_KP0 .. SDLK_KP9
 SDLK_KP_PERIOD
 SDLK_KP_DIVIDE / SDLK_KP_MULTIPLY
 SDLK_KP_MINUS / SDLK_KP_PLUS
 SDLK_KP_ENTER
 SDLK_KP_EQUALS
 SDLK_UP / SDLK_DOWN / SDLK_RIGHT / SDLK_LEFT
 SDLK_INSERT
 SDLK_HOME / SDLK_END
 SDLK_PAGEUP / SDLK_PAGEDOWN
 SDLK_F1 .. SDLK_F15
 SDLK_NUMLOCK / SDLK_CAPSLOCK / SDLK_SCROLLOCK
 SDLK_RSHIFT / SDLK_LSHIFT
 SDLK_RCTRL  / SDLK_LCTRL
 SDLK_RALT   / SDLK_LALT
 SDLK_RMETA  / SDLK_LMETA
 SDLK_LSUPER / SDLK_RSUPER
 SDLK_MODE
 SDLK_COMPOSE
 SDLK_HELP
 SDLK_PRINT
 SDLK_SYSREQ
 SDLK_BREAK
 SDLK_MENU
 SDLK_POWER
 SDLK_EURO
 SDLK_UNDO
</pre>
<p>Export tag ':keymod'</p>

<pre> KMOD_NONE
 KMOD_LSHIFT / KMOD_RSHIFT / KMOD_SHIFT
 KMOD_LCTRL  / KMOD_RCTRL  / KMOD_CTRL
 KMOD_LALT   / KMOD_RALT   / KMOD_ALT
 KMOD_LMETA  / KMOD_RMETA  / KMOD_META
 KMOD_NUM
 KMOD_CAPS
 KMOD_MODE
 KMOD_RESERVED
</pre> <h2>METHODS</h2> <h3>pump_events</h3>
<p>Pumps the event loop, gathering events from the input devices.</p>

<pre>        pump_events();
</pre>
<p>pump_events gathers all the pending input information from devices and places it on the event queue. Without calls to pump_events no events would ever be placed on the queue. Often the need for calls to pump_events is hidden from the user since &quot;poll_event&quot; and &quot;wait_event&quot; implicitly call pump_events. However, if you are not polling or waiting for events (e.g. you are filtering them), then you must call pump_events to force an event queue update.</p> <h3>peep_events (event, num_events, action, mask)</h3>
<p>Checks the event queue for messages and optionally returns them.</p>

<pre>        my $num_peep_events = SDL::Events::peep_events($event, 127, SDL_PEEKEVENT, SDL_ALLEVENTS);
</pre>
<p>If action is SDL_ADDEVENT, up to num_events events will be added to the back of the event queue.</p>
<p>If action is SDL_PEEKEVENT, up to num_events events at the front of the event queue, matching mask, will be returned and will not be removed from the queue.</p>
<p>If action is SDL_GETEVENT, up to num_events events at the front of the event queue, matching mask, will be returned and will be removed from the queue.</p>
<p>The mask parameter is a bitwise OR of SDL::Events::SDL_EVENTMASK(event_type), for all event types you are interested in</p>
<p>This function is thread-safe.</p>
<p>You may have to call pump_events before calling this function. Otherwise, the events may not be ready to be filtered when you call peep_events.</p>
<p>Examples of mask:</p>
<dl> 
<dt>SDL_EVENTMASK (SDL_KEYUP)</dt> 
 
<dt>(SDL_EVENTMASK (SDL_MOUSEBUTTONDOWN) | SDL_EVENTMASK (SDL_MOUSEBUTTONUP))</dt> 
 
<dt>SDL_ALLEVENTS</dt> 
 
<dt>SDL_KEYUPMASK</dt> 
 
<dt>SDL_ALLEVENTS ^ SDL_QUITMASK</dt> 

</dl>
<p><i>RETURN</i></p>
<p>Number of Events actually stored or -1 if there was an error</p> <h3>poll_event($event)</h3>
<p>Polls for currently pending events.</p>
<p>If $event is not NULL, the next event is removed from the queue and stored in the SDL::Event structure pointed to by $event.</p>
<p>As this function implicitly calls pump_events, you can only call this function in the thread that set the video mode with SDL::Video::set_video_mode.</p>
<p><i>RETURN</i></p>
<p>Returns 1 if there are any pending events, or 0 if there are none available.</p> <h3>push_event($event)</h3>
<p>Pushes an event onto the event queue</p>
<p>The event queue can actually be used as a two way communication channel. Not only can events be read from the queue, but the user can also push their own events onto it. event is a pointer to the event structure you wish to push onto the queue. The event is copied into the queue, and the caller may dispose of the memory pointed to after push_event returns.</p>
<p>Note: Pushing device input events onto the queue doesn't modify the state of the device within SDL.</p>
<p>This function is thread safe, and can be called from other threads safely.</p>
<p><i>RETURN</i></p>
<p>Returns 0 on success or -1 if the event couldn't be pushed.</p> <h3>wait_event($event)</h3>
<p>Waits indefinitely for the next available $event, returning 0 if there was an error while waiting for events, 1 otherwise.</p>
<p>If $event is not NULL, the next event is removed from the queue and stored in $event.</p>
<p>As this function implicitly calls SDL_PumpEvents, you can only call this function in the thread that SDL::Video::set_video_mode.</p>
<p><i>RETURN</i></p>
<p>0 if there was an error while waiting for events, 1 otherwise</p> <h3>set_event_filter</h3>
<p>Sets up a filter to process all events</p>

<pre>        my $filter = sub { if($_[0]-&gt;type == SDL_ACTIVEEVENT){ return 0} else{ return 1; }};
        SDL::Events::set_event_filter($filter);
</pre>
<p><i>PARAMETER</i></p>
<p>set_event_filter takes a coderef that it checks all events again. The callback gets a event in the stack</p>

<pre>        sub { my $event_to_test = shift; ...}
</pre>
<p>to filter the event return a 0, to pass the filter return a 1.</p>
<p>One <b>Caveat</b> is if you are filtering SDL_QUIT the event will be filtered if it is non-interrupt call ( Window closes normally ). If it is a interrupt SDL_QUIT it will be process on the next event poll.</p>
<p>Events pushed onto to the queue with SDL::Events::push_events or SDL::Events::peep_events do not get filtered.</p>
<p>This callback may run in a different thread.</p> <h3>get_key_state</h3>
<p>Get a snapshot of the current keyboard state</p>

<pre>        my $keys_ref = SDL::Events::get_key_state();
        print $keys_ref-&gt;[SDLK_RETURN]; # 1 if pressed , 0 if not pressed
</pre>
<p>Use SDL::Events::pump_events to update the state array.</p>
<p>This function gives you the current state after all events have been processed, so if a key or button has been pressed and released before you process events, then the pressed state will never show up in the get_key_state call.</p>
<p>This function doesn't take into account whether shift has been pressed or not.</p> <h3>get_mod_state</h3>
<p>Get the state of the modifier keys</p>
<p>Returns the current state of modifier keys</p>
<p>Return value is an OR'd combination of KMOD_*</p>

<pre> SDL::Events::pump_events; #get latest mod_state in buffers
 my $mod_state = SDL::Events::get_mod_state();
 # Check which ones are pressed with 
 # no mod pressed?
 
 print 'no_mod' if  ( $mod_state &amp; KMOD_NONE );
 # CTRL or ALT 
 print 'ctrl alt' if ($mod_state &amp; KMOD_CTRL || $mod_state &amp; KMOD_ALT );
</pre>
<p><i>MOD VALUES</i></p>
<dl> 
<dt>KMOD_NONE</dt> 
 
<dt>KMOD_LSHIFT</dt> 
 
<dt>KMOD_RSHIFT</dt> 
 
<dt>KMOD_LCTRL</dt> 
 
<dt>KMOD_RCTRL</dt> 
 
<dt>KMOD_LALT</dt> 
 
<dt>KMOD_RALT</dt> 
 
<dt>KMOD_LMETA</dt> 
 
<dt>KMOD_RMETA</dt> 
 
<dt>KMOD_NUM</dt> 
 
<dt>KMOD_CAPS</dt> 
 
<dt>KMOD_MODE</dt> 
 
<dt>KMOD_CTRL</dt> 
<dd>same as KMOD_LCTRL|KMOD_RCTRL</dd> 
<dt>KMOD_SHIFT</dt> 
<dd>same as KMOD_LSHIFT|KMOD_RSHIFT</dd> 
<dt>KMOD_ALT</dt> 
<dd>same as KMOD_LALT|KMOD_RALT</dd> 
<dt>KMOD_META</dt> 
<dd>same as KMOD_LMETA|KMOD_RMETA</dd>
</dl> <h3>set_mod_state</h3>
<p>Get the state of the modifier keys</p>
<p>The inverse of SDL::Events::get_mod_state allows you to impose modifier key states on your application.</p>
<p>Simply pass your desired modifier states into $modstate. This value can be a OR'd combination of any KMOD* constant.</p>

<pre> my $modstate = KMOD_LMETA | KMOD_LSHIFT;
</pre>
<p>Any KMOD_* constant see SDL::Events::get_mod_state for constants. <br/> SDL::Events::set_mod_state( $modstate );</p> <h3>event_state</h3>
<p>Allows you to set the state of processing certain events</p>

<pre> SDL::Events::event_state( $type, $state );
</pre>
<p>A list of $type(s) can be found in SDL::Event</p>
<p><i>STATES</i></p>
<dl> 
<dt>SDL_IGNORE</dt> 
<dd>The event of $type will be automatically dropper from the event queue and will not be filtered.</dd> 
<dt>SDL_ENABLE</dt> 
<dd>The event of $type will be processed normally. This is default.</dd> 
<dt>SDL_QUERY</dt> 
<dd>The current processing state of the $type will be returned</dd>
</dl> <h3>get_key_name</h3>
<p>Gets the name of the a SDL virtual keysym</p>

<pre> my $event = SDL::Event-&gt;new();
 while( SDL::Events::poll_event($event) )
 {
   my $key = $event-&gt;key_sym;
   $key_str = SDL::Events::get_key_name($key);
 }
</pre>
<p>Returns a string with the name of the key sym.</p> <h3>enable_unicode</h3>
<p>Enable/Disable UNICODE translation</p>

<pre>  my $previous_translation_mode = SDL::Events::enable_unicode( 1 ); #enable
     $previous_translation_mode = SDL::Events::enable_unicode( 0 ); #disables
</pre>
<p>To obtain the character codes corresponding to received keyboard events, Unicode translation must first be turned on using this function. The translation incurs a slight overhead for each keyboard event and is therefore disabled by default. For each subsequently received key down event, the unicode member of the SDL::Event::key_sym provided structure will be then contain the corresponding character code, or otherwise zero.</p>
<p>A value of 1 for enabling, 0 for disabling and -1 for unchanged. -1 is useful for querying the current translation mode.</p>
<p>Only key press events will be translated not release events.</p>
<p>Returns the previous translation mode as (1,0).</p> <h3>enable_key_repeat</h3>
<p>Sets keyboard repeat rate</p>

<pre> my $success = SDL::Events::enable_key_repeat( $delay, $interval );
</pre>
<p>Enables or disables the keyboard repeat rate. $delay specifies how long the key must be pressed before it begins repeating, it then repeats at the speed specified by $interval. Both $delay and $interval are expressed in milliseconds.</p>
<p>Setting $delay to 0 disables key repeating completely. Good default values are SDL_DEFAULT_REPEAT_DELAY and SDL_DEFAULT_REPEAT_INTERVAL.</p>
<p>Return 0 on success and -1 on fail.</p> <h3>get_mouse_state</h3>
<p>Retrieves the current state of the mouse</p>

<pre>  my ($mask,$x,$y) = @{ SDL::Events::get_mouse_state( ) };
  print 'Button Left pressed' if ($mask &amp; SDL_BUTTON_LMASK);    
  print 'Button Right pressed' if ($mask &amp; SDL_BUTTON_RMASK);   
  print 'Button Middle pressed' if ($mask &amp; SDL_BUTTON_MMASK);  
  print $x.','.$y;
</pre>
<p>The current button state is returned as a button $bitmask, which can be tested using the the above constants</p> <h3>get_relative_mouse_state</h3>
<p>Retrieves the current relative state of the mouse</p>

<pre>  my ($mask,$x,$y) = @{ SDL::Events::get_mouse_state( ) };
  print 'Button Left pressed' if ($mask &amp; SDL_BUTTON_LMASK);    
  print 'Button Right pressed' if ($mask &amp; SDL_BUTTON_RMASK);   
  print 'Button Middle pressed' if ($mask &amp; SDL_BUTTON_MMASK);  
  print $x.','.$y; # this is relative to the last position of the mouse
</pre>
<p>The current button state is returned as a button $bitmask, which can be tested using the the above constants</p> <h3>get_app_state</h3>
<p>Gets the state of the application</p>

<pre>        my $app_state = SDL::Events::get_app_state();
</pre>
<p>The $app_state is a bitwise combination of:</p>
<dl> 
<dt>SDL_APPMOUSEFOCUS</dt> 
<dd>Application has mouse focus  <pre>        warn 'mouse focus' if $app_state &amp; SDL_APPMOUSEFOCUS
    </pre> </dd> 
<dt>SDL_APPINPUTFOCUS</dt> 
<dd>Application has keyboard focus  <pre>        warn 'keyboard focus' if $app_state &amp; SDL_APPINPUTFOCUS
    </pre> </dd> 
<dt>SDL_APPACTIVE</dt> 
<dd>Application is visible  <pre>        warn 'Application Visible' if $app_state &amp; SDL_APPACTIVE
    </pre> </dd>
</dl> <h3>joystick_event_state</h3>
<p>Enable/disable joystick event polling</p>

<pre>        my $status = SDL::Events::joystick_event_state( $state );
</pre>
<p>This function is used to enable or disable joystick event processing. With joystick event processing disabled you will have to update joystick states with SDL::Joystick::update and read the joystick information manually. $state can be:</p>
<dl> 
<dt>SDL_QUERY</dt> 
 
<dt>SDL_ENABLE</dt> 
 
<dt>SDL_IGNORE</dt> 
<dd>Joystick event handling is default. Even if joystick event processing is enabled, individual joysticks must be opened before they generate events</dd>
</dl>
<p><b>Warning:</b> Calling this function may delete all events currently in SDL's event queue.</p>
<p>If $state is SDL_QUERY then the current state is returned, otherwise the new processing state is returned.</p> <h2>SEE ALSO</h2>
<p>SDL::Event, SDL::Video</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
