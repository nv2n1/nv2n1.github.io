---
title: "SDLx::Controller::Interface(3)"
name: "sdlx-controller-interface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdlx-controller-interface/"
description: "SDLx::Controller::Interface – Interface Physics and Rendering with the Controller with callbacks"
---

<p>SDLx::Controller::Interface – Interface Physics and Rendering with the Controller with callbacks</p> <h2>CATEGORY</h2>
<p>Extension, Controller</p> <h2>SYNOPSIS</h2>
<pre><code> use SDL;
 use SDLx::App;
 use SDLx::Controller::Interface;
 #SDLx::App is a controller
 my $app = SDLx::App-&gt;new(width =&gt; 200, height =&gt; 200 ); 
 my $ball = SDLx::Controller::Interface-&gt;new( x=&gt; 10, y =&gt; 50, v_x =&gt; 10, v_y=&gt; 20 );
 #Set the initial state of the ball's physics, this is optional
 $ball-&gt;set_acceleration( 
    sub { 
              my ($time, $current_state) = @_;
              return( 0, -10, 0 ); # Return accelerations (x,y,rotation)
        }
 );
 my $ball_render = sub {
       my $state = shift;
 
       $app-&gt;draw_rect( undef, 0 );
       $app-&gt;draw_rect( [$state-&gt;x, $state-&gt;y, 10,10], [255,0,0,255] );
       $app-&gt;update();
 };
 $ball-&gt;attach( $app, $ball_render, @params ); 
 $app-&gt;run();
 $ball-&gt;detach(); #can be called at anytime (for example when ball 'dies')</code></pre> <h2>METHODS</h2> <h3>set_acceleration</h3>
<p>Allows you to set the acceleration callback for defining the interface's behaviour in terms of x,y and rotation.</p>

<pre>  $interface-&gt;set_acceleration ( 
      sub {
         my ($time, $current_state) = @_; 
       
         return ( $accel_x, $accel_y, $torque );
      }
  );
</pre>
<p>These accelerations are arbitrary and can be set to any frame of reference. Your render callback will handle how to interpret it.</p>
<p>The callback will receive the time and the current state as a &quot;SDLx::Controller::State&quot; element.</p> <h3>attach</h3>
<p>Attaches the interface to a controller with a render callback</p>

<pre>  $interface-&gt;attach( $controller, $render, @params );
</pre>
<p>Where $render is a callback that receives the interpolated &quot;SDLx::Controller::State&quot;.</p>

<pre>  my $render = sub {
        my ($state, @params) = @_; 
        # draw the current $state.
  };
</pre>
<p>The @params are any extra parameters you would like to pass to the $render callback.</p> <h3>current</h3>
<pre>  my $current_state = $interface-&gt;current();
</pre>
<p>Returns the current state of the interface as a &quot;SDLx::Controller::State&quot;.</p> <h3>previous</h3>
<pre>  my $previous_state = $interface-&gt;previous();
</pre>
<p>Returns the previous state of the interface as a &quot;SDLx::Controller::State&quot;.</p> <h3>detach</h3>
<pre>  $interface-&gt;detach();
</pre>
<p>If $interface has been attach()'ed to any controller it will be detached now.</p> <h2>OTHER METHODS</h2>
<p>Don't use these unless you really really want to.</p> <h3>acceleration</h3>
<p>Call the acceleration callback once.</p> <h3>interpolate</h3>
<p>Interpolate the current state</p> <h3>evaluate</h3>
<p>Evaluate the new current and previous state.</p> <h3>update</h3>
<p>Update the states by integrating with time.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p>
