---

title: "desktop_color_depth(3)"
name: "desktop_color_depth"
section: "3"
letter: "d"
url: "/docs/linux/man/3-desktop_color_depth/"
description: "desktop_color_depth – Finds out the desktop color depth. Allegro game programming library."
---

<p>desktop_color_depth – Finds out the desktop color depth. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int desktop_color_depth();</code></pre><h2>DESCRIPTION</h2>
<p>Finds out the currently selected desktop color depth. You can use this information to make your program use the same color depth as the desktop, which will likely make it run faster because the graphic driver won't be doing unnecessary color conversions behind your back.</p>
<p>Under some OSes, switching to a full screen graphics mode may automatically change the desktop color depth. You have, therefore, to call this function before setting any graphics mode in order to retrieve the real desktop color depth. Example:</p>

<pre>   allegro_init();
   ...
   if ((depth = desktop_color_depth()) != 0) {
      set_color_depth(depth);
   }</pre> <h2>RETURN VALUE</h2>
<p>Returns the color depth or zero on platforms where this information is not available or does not apply.</p>
 <h2>SEE ALSO</h2>
<p><b>get_desktop_resolution</b>(3alleg4), <b>set_color_depth</b>(3alleg4), <b>set_gfx_mode</b>(3alleg4)</p>
