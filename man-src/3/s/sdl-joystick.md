---
title: "SDL::Joystick(3)"
name: "sdl-joystick"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl-joystick/"
description: "SDL::Joystick – SDL Bindings for the Joystick device"
---

<p>SDL::Joystick -- SDL Bindings for the Joystick device</p> <h2>CATEGORY</h2>
<p>Core, Joystick</p> <h2>SYNOPSIS</h2>
<pre><code> use SDL;
 use SDL::Joystick;
 
 SDL::init_sub_system(SDL_INIT_JOYSTICK);
 
 die('no joystick found') unless(SDL::Joystick::num_joysticks());
     
 my $joystick = SDL::Joystick-&gt;new(0);</code></pre><h2>METHODS</h2> <h3>num_joysticks</h3>
<pre> int SDL::Joystick::num_joysticks( void );
</pre>
<p>Counts and returns available joysticks.</p> <h3>name</h3>
<pre> string SDL::Joystick::name( index );
</pre>
<p>Get the implementation dependent name of joystick. The &quot;index&quot; parameter refers to the N'th joystick on the system.</p>

<pre> my $num_joysticks = SDL::Joystick::num_joysticks();
 printf(&quot;%d joysticks found\n&quot;, $num_joysticks);
 for($i = 0; $i &lt; $num_joysticks; $i++)
 {
     printf(&quot;%s\n&quot;, SDL::Joystick::name($i));
 }
</pre> <h3>new</h3>
<pre> object SDL::Joystick-&gt;new( index );
</pre>
<p>Opens a joystick for use within SDL. The &quot;index&quot; refers to the N'th joystick in the system. A joystick must be opened before it can be used.</p>

<pre> # Initialize the joystick subsystem
 SDL::init_sub_system(SDL_INIT_JOYSTICK);
 
 # Check for joystick
 if(SDL::Joystick::num_joysticks() &gt; 0)
 {
     # Open joystick
     my $joystick = SDL::Joystick-&gt;new(0);
 
     if($joystick)
     {
         printf(&quot;Opened Joystick 0\n&quot;);
         printf(&quot;Name: %s\n&quot;,              SDL::Joystick::name(0));
         printf(&quot;Number of Axes: %d\n&quot;,    SDL::Joystick::num_axes($joystick));
         printf(&quot;Number of Buttons: %d\n&quot;, SDL::Joystick::num_buttons($joystick));
         printf(&quot;Number of Balls: %d\n&quot;,   SDL::Joystick::num_balls($joystick));
     }
     else
     {
         printf(&quot;Couldn't open Joystick 0\n&quot;);
     }
 
     # Close if opened
     SDL::Joystick::close($joystick) if SDL::Joystick::opened(0);
 }
</pre> <h3>opened</h3>
<pre> int SDL::Joystick::opened( index );
</pre>
<p>Determines whether a joystick has already been opened within the application. &quot;index&quot; refers to the N'th joystick on the system.</p>
<p>Returns 1 if the joystick has been opened, or 0 if it has not.</p> <h3>index</h3>
<pre> int SDL::Joystick::index( object );
</pre>
<p>Returns the &quot;index&quot; of a given &quot;SDL_Joystick&quot; structure. See SDL::Joystick::new</p> <h3>num_axes</h3>
<pre> int SDL::Joystick::num_axes( object );
</pre>
<p>Return the number of axes available from a previously opened joystick. See SDL::Joystick::new</p> <h3>num_balls</h3>
<pre> int SDL::Joystick::num_balls( object );
</pre>
<p>Return the number of trackballs available from a previously opened joystick. See SDL::Joystick::new</p> <h3>num_hats</h3>
<pre> int SDL::Joystick::num_hats( object );
</pre>
<p>Gets the number of joystick hats from a previously opened joystick. See SDL::Joystick::new</p> <h3>num_buttons</h3>
<pre> int SDL::Joystick::num_buttons( object );
</pre>
<p>Gets the number of joystick buttons from a previously opened joystick. See SDL::Joystick::new</p> <h3>update</h3>
<pre> void SDL::Joystick::update();
</pre>
<p>Updates the state(position, buttons, etc.) of all open joysticks. If joystick events have been enabled with &quot;SDL::Joystick::event_state&quot; then this is called automatically in the event loop.</p> <h3>get_axis</h3>
<p>&quot;get_axis&quot; returns the current state of the given axis on the given joystick.</p>
<p>On most modern joysticks the X axis is usually represented by axis 0 and the Y axis by axis 1. The value returned by &quot;get_axis&quot; is a signed integer (-32768 to 32767) representing the current position of the axis, it may be necessary to impose certain tolerances on these values to account for jitter.</p>
<p><b>Note</b>: Some joysticks use axes 2 and 3 for extra buttons.</p>
<p>Returns a 16-bit signed integer representing the current position of the axis.</p>

<pre> my $joystick = SDL::Joystick-&gt;new(0);
 my $x_move   = SDL::Joystick::get_axis($joystick, 0);
 my $y_move   = SDL::Joystick::get_axis($joystick, 1);
</pre> <h3>get_hat</h3>
<pre> int SDL::Joystick::get_hat( object, int );
</pre>
<p>&quot;get_hat&quot; returns the current state of the given &quot;hat&quot; on the given &quot;joystick&quot;.</p>
<p>The current state is returned which is an OR'd combination of one or more of the following:</p>
<ul> <li>&quot;SDL_HAT_CENTERED&quot;</li> <li>&quot;SDL_HAT_UP&quot;</li> <li>&quot;SDL_HAT_RIGHT&quot;</li> <li>&quot;SDL_HAT_DOWN&quot;</li> <li>&quot;SDL_HAT_LEFT&quot;</li> <li>&quot;SDL_HAT_RIGHTUP&quot;</li> <li>&quot;SDL_HAT_RIGHTDOWN&quot;</li> <li>&quot;SDL_HAT_LEFTUP&quot;</li> <li>&quot;SDL_HAT_LEFTDOWN&quot;</li>
</ul>

<pre> my $joystick = SDL::Joystick-&gt;new(0);
 
 my $position = SDL::Joystick::get_hat($joystick, 0);
 
 print(&quot;hat is in position UP\n&quot;) if $position &amp; SDL_HAT_UP;
</pre> <h3>get_button</h3>
<pre> int SDL::Joystick::get_button( object, int );
</pre>
<p>&quot;get_button&quot; returns the current state of the given button on the given joystick.</p>
<p>Returns 1 if the button is pressed. Otherwise, 0.</p>

<pre> my $joystick    = SDL::Joystick-&gt;new(0);
 
 my $num_buttons = SDL::Joystick::num_buttons($joystick);
 
 for(my $i = 0; $i &lt; $num_buttons; $i++)
 {
     printf(&quot;button %d is %s\n&quot;, $i, SDL::Joystick::get_button($joystick, $i) ? 'pressed' : 'not pressed');
 }
 
 SDL::Joystick::close($joystick) if SDL::Joystick::opened(0);
</pre> <h3>get_ball</h3>
<pre> int SDL::Joystick::get_ball(SDL_Joystick $joystick, int $ball, int $dx, int $dy);
</pre>
<p>Get the ball axis change.</p>
<p>Trackballs can only return relative motion since the last call to SDL::Joystick::get_ball, these motion deltas are placed into &quot;dx&quot; and &quot;dy&quot;.</p>
<p>Returns 0 on success or -1 on failure</p>

<pre> my $delta_x  = 0;
 my $delta_y  = 0;
 my $joystick = SDL::Joystick-&gt;new(0);
 
 SDL::Joystick::update();
 
 printf(&quot;TrackBall Read Error!\n&quot;) if(SDL::JoystickGetBall($joystick, 0, $delta_x, $delta_y) == -1);
 printf(&quot;Trackball Delta- X:%d, Y:%d\n&quot;, delta_x, delta_y);
</pre> <h3>close</h3>
<pre> void SDL::Joystick::close( object );
</pre>
<p>Closes a previously opened joystick. See SDL::Joystick::new</p>

<pre> SDL::Joystick::close($joystick) if SDL::Joystick::opened(0);
</pre> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
