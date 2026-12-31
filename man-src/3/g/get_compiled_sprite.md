---

title: "get_compiled_sprite(3)"
name: "get_compiled_sprite"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_compiled_sprite/"
description: "get_compiled_sprite – Creates a compiled sprite using a bitmap as source. Allegro game programming library."
---

<p>get_compiled_sprite – Creates a compiled sprite using a bitmap as source. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
COMPILED_SPRITE *get_compiled_sprite(BITMAP *bitmap, int planar);</code></pre><h2>DESCRIPTION</h2>
<p>Creates a compiled sprite based on the specified bitmap (which must be a memory bitmap). Compiled sprites are device-dependent, so you have to specify whether to compile it into a linear or planar format. Pass FALSE as the second parameter if you are going to be drawing it onto memory bitmaps or mode 13h and SVGA screen bitmaps, and pass TRUE if you are going to draw it onto mode-X or Xtended mode screen bitmaps. Example:</p>

<pre>   COMPILED_SPRITE *cspr;
   BITMAP *bmp;
   ...
   /* Create compiled sprite from an existent bitmap. */
   cspr = get_compiled_sprite(bmp, 0);
   if (!cspr)
      abort_on_error(&quot;Couldn't create compiled sprite!&quot;);
   
   /* We don't need the bitmap any more.*/
   destroy_bitmap(bmp);
   
   /* Use the compiled sprite. */
   ...
   /* Destroy it when we don't need it any more. */
   destroy_compiled_sprite(cspr);
   </pre><p>Returns a pointer to the created compiled sprite, or NULL if the compiled sprite could not be created. Remember to free this compiled sprite later to avoid memory leaks.</p> <h2>SEE ALSO</h2>
<p><b>draw_compiled_sprite</b>(3alleg4), <b>destroy_compiled_sprite</b>(3alleg4)</p>
