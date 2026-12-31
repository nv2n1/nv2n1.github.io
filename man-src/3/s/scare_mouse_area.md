---
title: "scare_mouse_area(3)"
name: "scare_mouse_area"
section: "3"
letter: "s"
url: "/docs/linux/man/3-scare_mouse_area/"
description: "scare_mouse_area – Helper for hiding the mouse cursor before drawing in an area. Allegro game programming library."
---

<p>scare_mouse_area – Helper for hiding the mouse cursor before drawing in an area. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void scare_mouse_area(int x, int y, int w, int h);</code></pre><h2>DESCRIPTION</h2>
<p>Like scare_mouse(), but will only hide the cursor if it is inside the specified rectangle. Otherwise the cursor will simply be frozen in place until you call unscare_mouse(), so it cannot interfere with your drawing.</p>
 <h2>SEE ALSO</h2>
<p><b>unscare_mouse</b>(3alleg4), <b>scare_mouse</b>(3alleg4), <b>show_mouse</b>(3alleg4)</p>
