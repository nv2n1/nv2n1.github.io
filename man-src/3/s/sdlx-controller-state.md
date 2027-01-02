---
title: "SDLx::Controller::State(3)"
name: "sdlx-controller-state"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdlx-controller-state/"
description: "SDLx::Controller::State – the state of a SDLx::Controller::Interface"
---

<p>SDLx::Controller::State – the state of a SDLx::Controller::Interface</p> <h2>CATEGORY</h2>
<p>Extension, Controller</p> <h2>SYNOPSIS</h2>
<pre><code>  # you'll most likely get a State object from a SDLx::Controller::Interface
  # object. Just in case, here's how you would construct one by hand:
  my $state1 = SDLx::Controller::State-&gt;new;
  my $state2 = SDLx::Controller::State-&gt;new( $x, $y, $v_x, $v_y, $rotation, $ang_v );
  # attributes are just simple accessors:
  $state-&gt;x(10);
  $state-&gt;x;      # 10
  # same goes for the rest:
  $state-&gt;y;
  $state-&gt;ang_v;
  # etc.</code></pre><h2>DESCRIPTION</h2>
<p>A state object is a simple container for any given state inside a running SDLx::Controller::Interface instance.</p> <h2>METHODS</h2> <h3><b>new()</b></h3> <h3>new( $x, $y, $v_x, $v_y, $rotation, $ang_v )</h3>
<p>Creates a new state container object. Can optionally set the initial value of all its attributes (see below).</p> <h2>ACCESSORS</h2> <h3>x</h3>
<p>Accessor to get/set the x value, usually used to position the item or check for collisions.</p> <h3>y</h3>
<p>Accessor to get/set the y value, usually used to position the item or check for collisions.</p> <h3>v_x</h3>
<p>Accessor to get/set the x velocity of the instance, for moving objects dynamically.</p> <h3>v_y</h3>
<p>Accessor to get/set the y velocity of the instance, for moving objects dynamically.</p> <h3>rotation</h3>
<p>Accessor to get/set the rotation of the object, in degrees (0..360).</p> <h3>ang_v</h3>
<p>Accessor to get/set the angular velocity, for rotating objects dynamically.</p> <h3>AUTHORS</h3>
<p>See &quot;AUTHORS&quot; in SDL</p>
