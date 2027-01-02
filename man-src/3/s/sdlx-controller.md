---
title: "SDLx::Controller(3)"
name: "sdlx-controller"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdlx-controller/"
description: "SDLx::Controller – Handles the loops for events, movement and rendering"
---

<p>SDLx::Controller – Handles the loops for events, movement and rendering</p> <h2>CATEGORY</h2>
<p>Extension, Controller</p> <h2>SYNOPSIS</h2>
<pre><code> use SDLx::Controller;
 # create our controller object
 my $app = SDLx::Controller-&gt;new;
 
 # we could also do:
 my $app = SDLx::App-&gt;new;
 # because App is also a controller
 # register some callbacks
 $app-&gt;add_event_handler( \&amp;on_event );
 $app-&gt;add_move_handler( \&amp;on_move );
 $app-&gt;add_show_handler( \&amp;on_show );
 # run our game loop
 $app-&gt;run;</code></pre><h3>DESCRIPTION</h3><p>The core of an SDL application/game is the main loop, where you handle events and display your elements on the screen until something signals the end of the program. This usually goes in the form of:</p><pre><code>  while (1) {
      ...
  }</code></pre><p>The problem most developers face, besides the repetitive work, is to ensure the screen update is independent of the frame rate. Otherwise, your game will run at different speeds on different machines and this is never good (old MS-DOS games, anyone?).</p><p>One way to circumvent this is by capping the frame rate so it's the same no matter what, but this is not the right way to do it as it penalizes better hardware.</p><p>This module provides an industry-proven standard for frame independent movement. It calls the movement handlers based on time (hi-res seconds) rather than frame rate. You can add/remove handlers and control your main loop with ease.</p><h2>METHODS</h2> <h3>new</h3>
<pre> SDLx::Controller-&gt;new(
     dt    =&gt; 0.5,
     min_t =&gt; 0,
     event =&gt; $event_object,
 );
</pre>
<p>The &quot;dt&quot; parameter specifies the length, in seconds, of a full movement step, and defaults to 0.1. The &quot;dt&quot; can be anything and the game can still look the same. It is only when you change the &quot;dt&quot; without changing all the things in the movement step that are being multiplied by the first move argument that it will make a difference. If you lower the &quot;dt&quot;, everything will move faster than it did with it set higher, and vice-versa. This is useful to add slo-mo and fast-forward features to the game, all you would have to do is change the &quot;dt&quot;.</p>
<p>&quot;min_t&quot; specifies the minimum time, in seconds, that has to accumulate before any move or show handlers are called, and defaults to 1 / 60. Having the &quot;min_t&quot; at 1 / 60 ensures that the controller can update the screen at a maximum of 60 times per second. A &quot;V-Sync&quot; such as this is necessary to prevent video &quot;tear&quot;, which occurs when the app is updating faster than the monitor can display. Setting it to 0, as seen above, will let the app run as fast as it possibly can.</p>
<p>&quot;delay&quot; specifies a loop delay in millisecs to place on the controller loop. <b>NOTE:</b> Picking a good delay based on the needs can help reduce CPU load and pressure.</p>
<p>&quot;event&quot; is a SDL::Event object that events going to the event callbacks are polled in to. It defaults to &quot;SDL::Event-&gt;new()&quot;.</p>
<p>All parameters are optional.</p>
<p>Returns the new object.</p> <h3>run</h3>
<p>After creating and setting up your handlers (see below), call this method to activate the main loop. The main loop will run until &quot;stop&quot; is called.</p>
<p>All hooked functions will be called during the main loop, in this order:</p>
<dl> 
<dt>1. Events</dt> 
 
<dt>2. Movements</dt> 
 
<dt>3. Displaying</dt> 

</dl>
<p>Please refer to each handler below for information on received arguments. Note that the second argument received by every callback is the &quot;SDLx::Controller&quot; object.</p> <h3>stop</h3>
<p>Returns from the &quot;run&quot; loop.</p> <h3>pause</h3>
<p>Attempts to pause the application with a call to &quot;SDL::Events::wait_event&quot;. See SDL::Events.</p>
<p>Takes 1 argument which is a callback. The application waits for the next event with &quot;wait_event&quot;. When one is received, it is passed to the callback as the first argument, along with the &quot;SDLx::Controller&quot; object as the second argument. If the callback then returns a true value, &quot;pause&quot; will return. If the callback returns a false value, &quot;pause&quot; will repeat the process.</p>
<p>This can be used to easily implement a pause when the app loses focus:</p>

<pre> sub window {
     my ($e, $app) = @_;
     if($e-&gt;type == SDL_QUIT) {
         $app-&gt;stop;
         # quit handling is here so that the app
         # can be stopped while paused
     }
     elsif($e-&gt;type == SDL_ACTIVEEVENT) {
         if($e-&gt;active_state &amp; SDL_APPINPUTFOCUS) {
             if($e-&gt;active_gain) {
                 return 1;
             }
             else {
                 $app-&gt;pause(\&amp;window);
                 # recursive, but only once since the window
                 # can't lose focus again without gaining it first
             }
         }
     }
     return 0;
 }
</pre>
<p>Note: if you implement your own pause function, remember to update &quot;current_time&quot; to the current time when the application unpauses. This should be done with &quot;Time::HiRes::time&quot;. Otherwise, time will accumulate while the application is paused, and many movement steps will be called all at once when it unpauses.</p>
<p>Note 2: a pause will be potentially dangerous to the &quot;run&quot; cycle (even if you implement your own) unless called by an &quot;event&quot; callback.</p> <h3>paused</h3>
<p>Returns 1 if the app is paused, undef otherwise. This is only useful when used within code that will be run by &quot;pause&quot;:</p>

<pre> sub pause {
     # press P to toggle pause
     
     my ($e, $app) = @_;
     if($e-&gt;type == SDL_QUIT) {
         $app-&gt;stop;
         # quit handling is here so that the app
         # can be stopped while paused
     }
     elsif($e-&gt;type == SDL_KEYDOWN) {
         if($e-&gt;key_sym == SDLK_p) {
             # We're paused, so end pause
             return 1 if $app-&gt;paused;
             
             # We're not paused, so pause
             $app-&gt;pause(\&amp;pause);
         }
     }
     return 0;
 }
</pre> <h3>add_event_handler</h3>
<p>Register a callback to handle events. You can add as many subs as you need. Whenever a SDL::Event occurs, all registered callbacks will be triggered in order. Returns the order queue number of the added callback.</p>
<p>The first argument passed to registered callbacks is the SDL::Event object. The second is the &quot;SDLx::Controller&quot; object.</p>

<pre> sub stop {
    my ($event, $app) = @_;
    if($event-&gt;type == SDL_QUIT) {
        $app-&gt;stop;
    }
 }
 $app-&gt;add_event_handler(\&amp;stop);
</pre> <h3>add_move_handler</h3>
<p>Register a callback to update your objects. You can add as many subs as you need. Returns the order queue number of the added callback.</p>
<p>All registered callbacks will be triggered in order for as many &quot;dt&quot; as have happened between calls, and once more for any remaining time less than &quot;dt&quot;. The first argument passed to the callbacks is the portion of the step, which will be 1 for a full step, and less than 1 for a partial step. Movement values should be multiplied by this value. The full steps correspond to the amount of &quot;dt&quot; passed between calls, and the partial step corresponds to the call with the remaining time less than &quot;dt&quot;. The argument can be 0 if no time has passed since the last cycle. If you need to protect against this, set a &quot;min_t&quot;, or put a &quot;return unless $_[0]&quot; at the start of every move handler.</p>
<p>The second argument passed to the callbacks is the &quot;SDLx::Controller&quot; object. The third is the total amount of time passed since the call of &quot;run&quot;.</p>
<p>You should use these handlers to update your in-game objects, check collisions, etc. so you can check and/or update it as necessary.</p>

<pre> sub move_ball {
     my ($step, $app, $t) = @_;
     $ball-&gt;move_x( $ball-&gt;x_vel * $step );
     $ball-&gt;move_y( $ball-&gt;y_vel * $step );
 }
</pre> <h3>add_show_handler</h3>
<p>Register a callback to render objects. You can add as many subs as you need. Returns the order queue number of the added callback. All registered callbacks will be triggered in order, once per run of the &quot;run&quot; loop.</p>
<p>The first argument passed is the time, in seconds, since the previous call. The second is the &quot;SDLx::Controller&quot; object.</p>

<pre> sub show_ball {
     my ($delta, $app) = @_;
     $app-&gt;draw_rect(
         [ $ball-&gt;x, $ball-&gt;y, $ball-&gt;size, $ball-&gt;size ],
         $ball-&gt;colour
     );
 }
</pre> <h3>remove_move_handler( $index )</h3> <h3>remove_event_handler( $index )</h3> <h3>remove_show_handler( $index )</h3>
<p>Removes the handler with the given index from the respective calling queue.</p>
<p>You can also pass a coderef. The first coderef in the handler list that this matches will be removed.</p>
<p>Returns the removed handler.</p> <h3>remove_all_move_handlers</h3> <h3>remove_all_event_handlers</h3> <h3>remove_all_show_handlers</h3>
<p>Removes all handlers from the respective calling queue.</p> <h3>remove_all_handlers</h3>
<p>Quick access to removing all handlers at once.</p> <h3>dt</h3> <h3>min_t</h3> <h3>current_time</h3>
<p>If an argument is passed, modifies the corresponding value to the argument. &quot;dt&quot; and &quot;min_t&quot; will keep their old value until the beginning of the next &quot;run&quot; cycle.</p>
<p>Returns the corresponding value.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p> <h3>ACKNOWLEDGEMENTS</h3>
<p>The idea and base for this module comes from Lazy Foo's Frame Independent Movement &lt;http://www.lazyfoo.net/SDL_tutorials/lesson32/index.php&gt; tutorial, and Glenn Fiedler's Fix Your Timestep &lt;http://gafferongames.com/game-physics/fix-your-timestep/&gt; article on timing.</p>
