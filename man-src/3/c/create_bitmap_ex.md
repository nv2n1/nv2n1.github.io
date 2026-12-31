---

title: "create_bitmap_ex(3)"
name: "create_bitmap_ex"
section: "3"
letter: "c"
url: "/docs/linux/man/3-create_bitmap_ex/"
description: "create_bitmap_ex – Creates a memory bitmap specifying color depth. Allegro game programming library."
---

<p>create_bitmap_ex – Creates a memory bitmap specifying color depth. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
BITMAP *create_bitmap_ex(int color_depth, int width, int height);</code></pre><h2>DESCRIPTION</h2>
<p>Creates a bitmap in a specific color depth (8, 15, 16, 24 or 32 bits per pixel). Example:</p>

<pre>   /* Create screen sized bitmap in 32 bits per pixel. */
   BITMAP *bmp = create_bitmap_ex(32, SCREEN_W, SCREEN_H);
   if (!bmp)
      abort_on_error(&quot;Couldn't create bitmap!&quot;);
   /* Use the bitmap. */
   ...
   /* Destroy it when we don't need it any more. */
   destroy_bitmap(bmp);</pre> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the created bitmap, or NULL if the bitmap could not be created. Remember to free this bitmap later to avoid memory leaks.</p>

 <h2>SEE ALSO</h2>
<p><b>create_bitmap</b>(3alleg4), <b>create_sub_bitmap</b>(3alleg4), <b>create_video_bitmap</b>(3alleg4), <b>create_system_bitmap</b>(3alleg4), <b>destroy_bitmap</b>(3alleg4), <b>is_memory_bitmap</b>(3alleg4), <b>clear_bitmap</b>(3alleg4), <b>clear_to_color</b>(3alleg4), <b>ex12bit</b>(3alleg4), <b>exlights</b>(3alleg4), <b>exrgbhsv</b>(3alleg4), <b>extrans</b>(3alleg4)</p>
