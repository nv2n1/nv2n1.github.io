---
title: "X11::XCB::Rect(3)"
name: "x11-xcb-rect"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-xcb-rect/"
description: "X11::XCB::Rect – represents a rectangle"
---

<p>X11::XCB::Rect – represents a rectangle</p> <h2>SYNOPSIS</h2>
<pre><code>  my $rect = X11::XCB::Rect-&gt;new(x =&gt; 0, y =&gt; 0, width =&gt; 300, height =&gt; 400);</code></pre><p>But in most cases, you should be able to coerce a rect from an arrayref:</p><pre><code>  my $window = $x-&gt;root-&gt;create_child(
    rect =&gt; [0, 0, 300, 300],
    class =&gt; WINDOW_CLASS_INPUT_OUTPUT,
  );</code></pre>
