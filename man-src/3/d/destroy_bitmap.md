---

title: "destroy_bitmap(3)"
name: "destroy_bitmap"
section: "3"
letter: "d"
url: "/docs/linux/man/3-destroy_bitmap/"
description: "destroy_bitmap – Destroys any type of created bitmap. Allegro game programming library."
---

<p>destroy_bitmap – Destroys any type of created bitmap. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void destroy_bitmap(BITMAP *bitmap);</code></pre><h2>DESCRIPTION</h2>
<p>Destroys a memory bitmap, sub-bitmap, video memory bitmap, or system bitmap when you are finished with it. If you pass a NULL pointer this function won't do anything. See above for the restrictions as to when you are allowed to destroy the various types of bitmaps.</p>
<p>The bitmap must not have a mouse cursor shown on it at the time it is destroyed.</p>
 <h2>SEE ALSO</h2>
<p><b>create_bitmap</b>(3alleg4), <b>load_bitmap</b>(3alleg4), <b>show_mouse</b>(3alleg4)</p>
