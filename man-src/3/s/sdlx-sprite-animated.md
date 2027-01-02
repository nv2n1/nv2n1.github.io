---
title: "SDLx::Sprite::Animated(3)"
name: "sdlx-sprite-animated"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdlx-sprite-animated/"
description: "SDLx::Sprite::Animated – create animated SDL sprites easily!"
---

<p>SDLx::Sprite::Animated – create animated SDL sprites easily!</p> <h2>CATEGORY</h2>
<p>Extension</p> <h2>SYNOPSIS</h2>
<pre><code>  use SDLx::Sprite::Animated;
  # simplest possible form, where 'hero.png' is an image containing
  # fixed-length sprites in sequence. It doesn't matter if they are
  # placed vertically or horizontally, as long as the the widest
  # side is a multiple of the (narrowest) other. The widget will
  # automatically divide it in the proper frames, provided there is
  # no slack space between each frame.
  my $animation = SDLx::Sprite::Animated-&gt;new-&gt;load('hero.png');
  # that's it! Defaults are sane enough to DWIM in simple cases,
  # so you just have to call draw() on the right place. If you
  # need to setup your animation or have more control over it,
  # feel free to use the attributes and methods below.
  # these are the most useful methods to use in your game loop
  # (or wherever you want to manipulate the animation):
  $animation-&gt;next;
  $animation-&gt;previous;
  $animation-&gt;reset;
  $animation-&gt;current_frame;   # current frame number
  $animation-&gt;current_loop;    # current loop number
  # you can control positioning just like a regular SDLx::Sprite:
  $animation-&gt;rect
  $animation-&gt;x;
  $animation-&gt;y;
  # just like a regular Sprite, we fetch our source rect from -&gt;clip,
  # updating it on each call to -&gt;next (or -&gt;previous, or -&gt;reset).
  # If source rects for your animation are further apart (or less)
  # than the rect's width and height, you can adjust the animation
  # x/y offsets:
  $animation-&gt;step_x(15);
  $animation-&gt;step_y(30);
  $animation-&gt;draw($screen); # remember to do this! :)
  # we can also call -&gt;next() automatically after each draw():
  $animation-&gt;start;
  $animation-&gt;stop;
  # default is to go to the next frame at each draw(). If this is
  # too fast for you, change the attribute below:
  $animation-&gt;ticks_per_frame(10);
  # select type of animation loop when it reaches the last frame:
  $animation-&gt;type('circular'); # restarts loop at the beginning
  $animation-&gt;type('reverse');  # goes backwards
  $animation-&gt;max_loops(3); 0 or undef for infinite looping
  # as usual, you can setup most of the above during object spawning
  my $animation = SDLx::Sprite::Animated-&gt;new(
                       image  =&gt; 'hero.png',
                       rect   =&gt; SDL::Rect-&gt;new(...),
                       step_x =&gt; 20,
                       step_y =&gt; 0,
                       ...
                  );</code></pre><h2>DESCRIPTION</h2>
<p>An animation is a series of frames that are played in order. Frames are loaded from an image, usually referred to as a Sprite Sheet or Sprite Strip.</p>
<p>This module let's you interact with such strips and create sprite animations just as easily as you would manipulate a regular SDLx::Sprite object.</p> <h2>WARNING! VOLATILE CODE AHEAD</h2>
<p>This is a new module and the API is subject to change without notice. If you care, please join the discussion on the #sdl IRC channel in <i>irc.perl.org</i>. All thoughts on further improving the API are welcome.</p>
<p>You have been warned :)</p> <h2>ATTRIBUTES AND METHODS</h2>
<p>SDLx::Sprite::Animated is a <b>subclass</b> of SDLx::Sprite, inheriting all its attributes and methods. Please refer to that module's documentation for information on those.</p>
<p>The one difference in behavior is that, while a standard SDLx::Sprite uses &quot;-&gt;clip()&quot; to select the part of the surface to display, SDLx::Sprite::Animated treats &quot;-&gt;clip()&quot; as the <b>initial</b> rect, from which to start the animation.</p>
<p>The following attributes and methods are available:</p> <h3>new</h3> <h3>new( %options )</h3>
<p>Creates a new SDLx::Sprite::Animated object. No option is mandatory. It accepts all the options from a regular SDLx::Sprite object plus these:</p>
<ul> <li>step_x =&gt; $integer <p>Uses $integer as the number of pixels to move on the x-axis (left-to-right, 0 being no dislocation whatsoever, when the strip goes from top to bottom) to reach the next frame.</p> </li> <li>step_y =&gt; $integer <p>Uses $integer as the number of pixels to move on the y-axis (top-to-bottom, 0 being no dislocation whatsoever, when the strip goes from left to right) to reach the next frame.</p> </li> <li>max_loops =&gt; $integer <p>Uses $integer as the number of times to loop the animation (when it reaches the end of the strip).</p> </li> <li>ticks_per_frame =&gt; $integer <p>Uses $integer to set how many calls to <b>draw()</b> must be issued before we go to the next frame during autoplay (i.e. between calls to <b>start()</b> and <b>stop()</b>).</p> </li> <li>type =&gt; $string <p>Uses $string to set the type of animation loop when it reaches the last frame in the strip. See the <b>type()</b> method below for information on available looping types.</p> </li> <li>sequences =&gt; { $string =&gt; [ [ $x1, $y1 ], [ $x2, $y2 ], ... ], ... } <p>Uses the supplied hashref to define named sequences of frames.</p> </li> <li>sequence =&gt; $string <p>Uses $string to set the current sequence.</p> </li>
</ul> <h3><b>step_x()</b></h3> <h3>step_x( $integer )</h3>
<p>Uses $integer as the number of pixels to move on the x-axis (left-to-right, 0 being no dislocation whatsoever, when the strip goes from top to bottom) to reach the next frame.</p>
<p>Defaults to the same width as the <b>clip()</b> rect.</p> <h3><b>step_y()</b></h3> <h3>step_y( $integer )</h3>
<p>Uses $integer as the number of pixels to move on the y-axis (top-to-bottom, 0 being no dislocation whatsoever, when the strip goes from left to right) to reach the next frame.</p>
<p>Defaults to the same height as the <b>clip()</b> rect.</p> <h3><b>max_loops()</b></h3> <h3>max_loops( $integer )</h3>
<p>Uses $integer as the number of times to loop the animation (when it reaches the end of the strip). After that <b>all calls to previous() or next() will be no-ops</b>.</p>
<p>Set it to 0 or &quot;undef&quot; to allow infinite loops. Default is 0 (infinite).</p> <h3><b>ticks_per_frame()</b></h3> <h3>ticks_per_frame( $integer )</h3>
<p>Uses $integer to set how many calls to <b>draw()</b> must be issued before we go to the next frame during autoplay (i.e. between calls to <b>start()</b> and <b>stop()</b>).</p>
<p>Default is just 1 tick per frame, so you might want to change this if it's too fast.</p> <h3><b>type()</b></h3> <h3>type( $string )</h3>
<p>Uses $string to set the type of animation loop when it reaches the last frame in the strip. Available looping types are:</p>
<ul> <li>'circular' <p>Restarts loop at the beginning of the strip. If you have 4 frames, the flow will be 1-2-3-4-1-2-3-4-1-2-3-4-1-2-... up until the number of loops you set in the <b>max_loops()</b> attribute.</p> </li> <li>'reverse' <p>Loops back and forth on the strip. If you have 4 frames, the flow will be 1-2-3-4-3-2-1-2-3-4-3-2-... up until the number of loops you set in the <b>max_loops()</b> attribute.</p> </li>
</ul>
<p>Case is irrelevant for <b>type()</b>, so for example 'Circular', 'CIRCULAR' and 'CiRcUlAr' are all accepted as 'circular'. The return value is guaranteed to be lowercase.</p>
<p>Default value is 'circular'.</p> <h3>set_sequences( $string =&gt; [ [ $x1, $y1 ], [ $x2, $y2 ], ... ], ... )</h3>
<p>Uses the supplied hashref to define named sequences of frames. Replaces any previously defined sequences.</p> <h3>sequence( $string )</h3>
<p>Uses $string to set the current sequence. Goes to the first frame in the sequence and resets the loop counter.</p> <h3><b>next()</b></h3>
<p>Goes to the next frame in the strip. Calling this method will also reset the tick counter used by <b>ticks_per_frame()</b>.</p>
<p>If <b>max_loops()</b> has reached its limit, this will be a no-op.</p>
<p>Returns the object, allowing method chaining.</p> <h3><b>previous()</b></h3>
<p>Goes to the previous frame in the strip. Calling this method will also reset the tick counter used by <b>ticks_per_frame()</b>.</p>
<p>If <b>max_loops()</b> has reached its limit, this will be a no-op.</p>
<p>Returns the object, allowing method chaining.</p> <h3><b>reset()</b></h3>
<p>Goes to the first frame in the strip, meaning whatever clip is set to.</p>
<p>If <b>max_loops()</b> has reached its limit, this will be a no-op.</p>
<p>Returns the object, allowing method chaining.</p> <h3><b>current_frame()</b></h3>
<p>Returns the current frame number. Note that this is 1-based (first frame is 1, second is 2, etc).</p> <h3><b>current_loop()</b></h3>
<p>Returns the loop counter, i.e. which run number is it at. This is also 1-based (first time is 1, second time is 2, etc). Note that we only keep track of the counter if <b>max_loops()</b> is set to a finite number. Otherwise, this will be a no-op.</p> <h2><b>start()</b></h2>
<p>After you call this method, the object will issue a call to &quot;-&gt;next()&quot; automatically for you every time &quot;-&gt;draw()&quot; is called ticks_per_frame() times.</p>
<p>If you want to stop autoplay, see stop() below.</p>
<p>Default is off (no autoplay).</p> <h2><b>stop()</b></h2>
<p>Stops autoplay. After you call this, the object will need you to call &quot;-&gt;previous()&quot; and &quot;-&gt;next()&quot; explicitly to change frames.</p>
<p>To resume autoplay from wherever you are, use start().</p>
<p>If you want to restart autoplay from the initial frame, just do:</p>

<pre>  $sprite-&gt;reset-&gt;start;
</pre> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in SDL.</p> <h2>SEE ALSO</h2>
<p>SDL::Surface, SDL</p>
