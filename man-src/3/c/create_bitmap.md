---

title: "create_bitmap(3)"
name: "create_bitmap"
section: "3"
letter: "c"
url: "/docs/linux/man/3-create_bitmap/"
description: "create_bitmap – Creates a memory bitmap. Allegro game programming library."
---

<p>create_bitmap – Creates a memory bitmap. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
BITMAP *create_bitmap(int width, int height);</code></pre><h2>DESCRIPTION</h2>
<p>Creates a memory bitmap sized width by height. The bitmap will have clipping turned on, and the clipping rectangle set to the full size of the bitmap. The image memory will not be cleared, so it will probably contain garbage: you should clear the bitmap before using it. This routine always uses the global pixel format, as specified by calling set_color_depth(). The minimum height of the BITMAP must be 1 and width can't be negative. Example:</p>

<pre>   /* Create a 10 pixel tall bitmap, as wide as the screen. */
   BITMAP *bmp = create_bitmap(SCREEN_W, 10);
   if (!bmp)
      abort_on_error(&quot;Couldn't create bitmap!&quot;);
   /* Use the bitmap. */
   ...
   /* Destroy it when we don't need it any more. */
   destroy_bitmap(bmp);</pre> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the created bitmap, or NULL if the bitmap could not be created. Remember to free this bitmap later to avoid memory leaks.</p>
 <h2>SEE ALSO</h2>
<p><b>create_bitmap_ex</b>(3alleg4), <b>create_sub_bitmap</b>(3alleg4), <b>create_video_bitmap</b>(3alleg4), <b>create_system_bitmap</b>(3alleg4), <b>destroy_bitmap</b>(3alleg4), <b>set_color_depth</b>(3alleg4), <b>is_memory_bitmap</b>(3alleg4), <b>clear_bitmap</b>(3alleg4), <b>clear_to_color</b>(3alleg4)</p>
