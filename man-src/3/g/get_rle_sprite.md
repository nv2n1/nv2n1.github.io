---

title: "get_rle_sprite(3)"
name: "get_rle_sprite"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_rle_sprite/"
description: "get_rle_sprite – Creates an RLE sprite using a bitmap as source. Allegro game programming library."
---

<p>get_rle_sprite – Creates an RLE sprite using a bitmap as source. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
RLE_SPRITE *get_rle_sprite(BITMAP *bitmap);</code></pre><h2>DESCRIPTION</h2>
<p>Creates an RLE sprite based on the specified bitmap (which must be a memory bitmap). Remember to free this RLE sprite later to avoid memory leaks. Example:</p>

<pre>   RLE_SPRITE *rle;
   BITMAP *bmp;
   ...
   /* Create RLE sprite from an existent bitmap. */
   rle = get_rle_sprite(bmp);
   if (!rle)
      abort_on_error(&quot;Couldn't create RLE sprite!&quot;);
      
   /* We don't need the bitmap any more.*/
   destroy_bitmap(bmp);
   
   /* Use the RLE sprite. */
   ...
   /* Destroy it when we don't need it any more. */
   destroy_rle_sprite(rle);</pre> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the created RLE sprite, or NULL if the RLE sprite could not be created. Remember to free this RLE sprite later to avoid memory leaks.</p>
 <h2>SEE ALSO</h2>
<p><b>draw_rle_sprite</b>(3alleg4), <b>destroy_rle_sprite</b>(3alleg4)</p>
