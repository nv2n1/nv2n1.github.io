---
title: "mouse_pos(3)"
name: "mouse_pos"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mouse_pos/"
description: "mouse_x, mouse_y, mouse_z, mouse_w, mouse_b, mouse_pos – Global variable with the mouse position/button state. Allegro game programming library."
---

<p>mouse_x, mouse_y, mouse_z, mouse_w, mouse_b, mouse_pos – Global variable with the mouse position/button state. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
extern volatile int mouse_x;
extern volatile int mouse_y;
extern volatile int mouse_z;
extern volatile int mouse_w;
extern volatile int mouse_b;
extern volatile int mouse_pos;</code></pre><h2>DESCRIPTION</h2>
<p>Global variables containing the current mouse position and button state. Wherever possible these values will be updated asynchronously, but if mouse_needs_poll() returns TRUE, you must manually call poll_mouse() to update them with the current input state. The `mouse_x' and `mouse_y' positions are integers ranging from zero to the bottom right corner of the screen. The `mouse_z' and `mouse_w' variables hold the current vertical and horizontal wheel position, when using an input driver that supports wheel mice. The `mouse_b' variable is a bitfield indicating the state of each button: bit 0 is the left button, bit 1 the right, and bit 2 the middle button. Additional non standard mouse buttons might be available as higher bits in this variable. Usage example:</p>

<pre>   if (mouse_b &amp; 1)
      printf(&quot;Left button is pressed\n&quot;);
   
   if (!(mouse_b &amp; 2))
      printf(&quot;Right button is not pressed\n&quot;);
   </pre><p>The `mouse_pos' variable has the current X coordinate in the upper 16 bits and the Y in the lower 16 bits. This may be useful in tight polling loops where a mouse interrupt could occur between your reading of the two separate variables, since you can copy this value into a local variable with a single instruction and then split it up at your leisure. Example:</p>
<pre>   int pos, x, y;
   
   pos = mouse_pos;
   x = pos &gt;&gt; 16;
   y = pos &amp; 0x0000ffff;
   </pre>

 <h2>SEE ALSO</h2>
<p><b>install_mouse</b>(3alleg4), <b>poll_mouse</b>(3alleg4), <b>mouse_needs_poll</b>(3alleg4), <b>exalpha</b>(3alleg4), <b>exlights</b>(3alleg4), <b>exmouse</b>(3alleg4), <b>exshade</b>(3alleg4), <b>exspline</b>(3alleg4), <b>extrans</b>(3alleg4)</p>
