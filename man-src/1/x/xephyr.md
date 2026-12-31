---
title: "xephyr(1)"
name: "xephyr"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xephyr/"
description: "Xephyr – X server outputting to a window on a pre-existing X display"
---

<p>Xephyr – X server outputting to a window on a pre-existing X display</p> <h2>SYNOPSIS</h2>
<pre><code>Xephyr [:display] [option ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>Xephyr</b> is a kdrive server that outputs to a window on a pre-existing &quot;host&quot; X display. Think <i>Xnest</i> but with support for modern extensions like composite, damage and randr.</p>
<p>Unlike <i>Xnest</i> which is an X proxy, i.e. limited to the capabilities of the host X server, <b>Xephyr</b> is a real X server which uses the host X server window as &quot;framebuffer&quot; via fast SHM XImages.</p>
<p>It also has support for &quot;visually&quot; debugging what the server is painting.</p> <h2>OPTIONS</h2>
<p>The server accepts all the standard options of <a href="/docs/linux/man/1-xserver/">Xserver</a>(1) and the following additional options:</p>
<dl> 
<dt><b>-screen</b><i> width</i><b>x</b><i>height</i></dt> 
<dd>sets the screen size.</dd> 
<dt><b>-parent</b><i> id</i></dt> 
<dd>uses existing window <i>id .</i> If a <b>-screen</b> argument follows a <b>-parent</b> argument, this screen is embedded into the given window.</dd> 
<dt><b>-host-cursor</b></dt> 
<dd>set 'cursor acceleration': The host's cursor is reused. This is only really there to aid debugging by avoiding server paints for the cursor. Performance improvement is negligible.</dd> 
<dt><b>-resizeable</b></dt> 
<dd>Allow the Xephyr window to be resized, even if not embedded into a parent window. By default, the Xephyr window has a fixed size.</dd> 
<dt><b>-no-host-grab</b></dt> 
<dd>Disable grabbing the keyboard and mouse.</dd>
</dl> <h2>SIGNALS</h2>
<p>Send a SIGUSR1 to the server (e.g. pkill -USR1 Xephyr) to toggle the debugging mode. In this mode red rectangles are painted to screen areas getting painted before painting the actual content. The delay between this can be altered by setting a XEPHYR_PAUSE env var to a value in micro seconds.</p> <h2>CAVEATS</h2>
<ul> <li>Rotated displays are currently updated via full blits. This is slower than a normal orientated display. Debug mode will therefore not be of much use rotated.</li> <li>The '-host-cursor' cursor is static in its appearance.</li> <li>The build gets a warning about 'nanosleep'. I think the various '-D' build flags are causing this. I haven't figured as yet how to work round it. It doesn't appear to break anything however.</li> <li>Keyboard handling is basic but works.</li> <li>Mouse button 5 probably won't work.</li>
</ul> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-x/">X</a>(7), <a href="/docs/linux/man/1-xserver/">Xserver</a>(1)</p> <h2>AUTHOR</h2>
<p>Matthew Allum &lt;mallum@o-hand.com&gt; 2004</p>
