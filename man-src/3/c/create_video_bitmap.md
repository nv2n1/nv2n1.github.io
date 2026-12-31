---

title: "create_video_bitmap(3)"
name: "create_video_bitmap"
section: "3"
letter: "c"
url: "/docs/linux/man/3-create_video_bitmap/"
description: "create_video_bitmap – Creates a video memory bitmap. Allegro game programming library."
---

<p>create_video_bitmap – Creates a video memory bitmap. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
BITMAP *create_video_bitmap(int width, int height);</code></pre><h2>DESCRIPTION</h2>
<p>Allocates a video memory bitmap of the specified size. This can be used to allocate offscreen video memory for storing source graphics ready for a hardware accelerated blitting operation, or to create multiple video memory pages which can then be displayed by calling show_video_bitmap(). Read the introduction of this chapter for a comparison with other types of bitmaps and other specific details.</p>
<p>Warning: video memory bitmaps are usually allocated from the same space as the screen bitmap, so they may overlap with it; it is therefore not a good idea to use the global screen at the same time as any surfaces returned by this function.</p> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the bitmap on success, or NULL if you have run out of video ram. Remember to destroy this bitmap before any subsequent call to set_gfx_mode().</p>
 <h2>SEE ALSO</h2>
<p><b>create_bitmap</b>(3alleg4), <b>create_bitmap_ex</b>(3alleg4), <b>create_system_bitmap</b>(3alleg4), <b>create_sub_bitmap</b>(3alleg4), <b>destroy_bitmap</b>(3alleg4), <b>screen</b>(3alleg4), <b>show_video_bitmap</b>(3alleg4), <b>gfx_capabilities</b>(3alleg4), <b>is_video_bitmap</b>(3alleg4), <b>clear_bitmap</b>(3alleg4), <b>clear_to_color</b>(3alleg4), <b>ex3buf</b>(3alleg4), <b>exaccel</b>(3alleg4), <b>exflip</b>(3alleg4), <b>exupdate</b>(3alleg4)</p>
