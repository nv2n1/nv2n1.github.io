---
title: "Tk::Splashscreen(3)"
name: "tk-splashscreen"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-splashscreen/"
description: "Tk::Splashscreen – display a Splashscreen during program initialization."
---

<p>Tk::Splashscreen – display a Splashscreen during program initialization.</p> <h2>SYNOPSIS</h2>
<pre><code> $splash = $parent-&gt;Splashscreen(-opt =&gt; val, ... );</code></pre><h2>DESCRIPTION</h2>
<p>For programs that require large load times, it's a common practice to display a Splashscreen that occupies the user's attention. This Toplevel mega widget provides all the display, destroy and timing events. All you do it create the Splashscreen mega widget, populate it as you see fit, then invoke <b>Splash()</b> to display it and <b>Destroy()</b> to tear it down.</p>
<p>Important note: be sure to sprinkle <b>update()</b> calls throughout your initialization code so that any Splashscreen events are handled. Remember, the screen may be animated, or the user may be simply moving the Splashscreen about.</p> <h2>OPTIONS</h2>
<p>The following option/value pairs are supported:</p>
<dl> 
<dt><b>-milliseconds</b></dt> 
<dd>The minimum number of milliseconds the Splashscreen should remain on the screen. Default is 0, which means that the Splashscreen is destroyed as soon as <b>Destroy()</b> is called. Otherwise, <b>Destroy()</b> waits for the specified time interval to elapse before destroying the Splashscreen.</dd>
</dl> <h2>METHODS</h2> <h3>$splash-&gt;Splash([<b>milliseconds</b>]);</h3>
<p>If <b>milliseconds</b> is specified, it's the minimum number of milliseconds the Splashscreen should remain on the screen. This value takes precedence over that specified on the Splashscreen constructor call.</p> <h3>$splash-&gt;Destroy([<b>milliseconds</b>]);</h3>
<p>If <b>milliseconds</b> is specified, it's the minimum number of milliseconds the Splashscreen should remain on the screen. This value takes precedence over that specified on the <b>Splash()</b> call, which takes precedence over that specified during Splashscreen construction.</p> <h2>BINDINGS</h2> <h3>&lt;ButtonPress-3&gt;</h3>
<p>Notifies the Splashscreen to set a mark for an impending move.</p> <h3>&lt;ButtonRelease-3&gt;</h3>
<p>Moves the Splashscreen from the mark to the cursor's current position.</p> <h2>ADVERTISED WIDGETS</h2>
<p>Component subwidgets can be accessed via the <b>Subwidget</b> method. This mega widget has no advertised subwidgets. Instead, treat the widget reference as a Toplevel and populate it as desired.</p> <h2>EXAMPLE</h2>
<pre> $splash = $mw-&gt;Splashscreen;
 ... populate the Splashscreen toplevel as desired ...
 $splash-&gt;Splash(4000);
 ... program initialization ...
 $splash-&gt;Destroy;
</pre> <h2>AUTHOR</h2>
<p>Stephen.O.Lidie@Lehigh.EDU</p>
<p>Copyright (C) 2001 - 2002, Steve Lidie. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>KEYWORDS</h2>
<p>Splashscreen, Toplevel</p>
