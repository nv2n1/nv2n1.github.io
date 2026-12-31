---

title: "create_system_bitmap(3)"
name: "create_system_bitmap"
section: "3"
letter: "c"
url: "/docs/linux/man/3-create_system_bitmap/"
description: "create_system_bitmap – Creates a system memory bitmap. Allegro game programming library."
---

<p>create_system_bitmap – Creates a system memory bitmap. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
BITMAP *create_system_bitmap(int width, int height);</code></pre><h2>DESCRIPTION</h2>
<p>Allocates a system memory bitmap of the specified size. Read the introduction of this chapter for a comparison with other types of bitmaps and other specific details.</p> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the bitmap on success, NULL otherwise. Remember to destroy this bitmap before any subsequent call to set_gfx_mode().</p>
 <h2>SEE ALSO</h2>
<p><b>create_bitmap</b>(3alleg4), <b>create_bitmap_ex</b>(3alleg4), <b>create_video_bitmap</b>(3alleg4), <b>create_sub_bitmap</b>(3alleg4), <b>destroy_bitmap</b>(3alleg4), <b>is_system_bitmap</b>(3alleg4), <b>clear_bitmap</b>(3alleg4), <b>clear_to_color</b>(3alleg4), <b>exupdate</b>(3alleg4)</p>
