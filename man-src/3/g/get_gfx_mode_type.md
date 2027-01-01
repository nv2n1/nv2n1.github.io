---
title: "get_gfx_mode_type(3)"
name: "get_gfx_mode_type"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_gfx_mode_type/"
description: "get_gfx_mode_type – Retrieves type information for a specific graphics card. Allegro game programming library."
---

<p>get_gfx_mode_type – Retrieves type information for a specific graphics card. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int get_gfx_mode_type(int graphics_card);</code></pre><h2>DESCRIPTION</h2>
<p>This function lets you determine the types of operating modes that a specific graphics card driver operates in. It will tell you whether it is a windowed, fullscreen, definitely windowed or fullscreen, and/or a magic driver.</p>
<p>The value returned is a bitfield consisting of these fields:</p>
<p><b>GFX_TYPE_UNKNOWN</b> <b>GFX_TYPE_WINDOWED</b> <b>GFX_TYPE_FULLSCREEN</b> <b>GFX_TYPE_DEFINITE</b> <b>GFX_TYPE_MAGIC</b></p>

<p>The return value will only be equivalent to GFX_TYPE_UNKNOWN when it is a driver unrecognized on that platform, or it is a bogus value. Test for the other types by using a bitwise AND. If the driver is windowed or fullscreen, it will also have the definite flag set. For example,</p>

<pre>   int gfx_type = get_gfx_mode_type(GFX_AUTODETECT_WINDOWED);
   </pre><p>gfx_type would have the GFX_TYPE_WINDOWED, GFX_TYPE_DEFINITE, and GFX_TYPE_MAGIC flags set.</p><p>Allegro needs to be initialized first.</p>
<p>Example:</p>

<pre>   /* Accept the use of only windowed drivers in our selection dialog */
   int accept_windowed(int card , int w , int h , int color_depth)
   {
      if (get_gfx_mode_type(card) &amp; GFX_TYPE_WINDOWED)
         return 0;
      return 1;
   }
   
   /* In main: */
   gfx_mode_select_filter(&amp;card, &amp;w, &amp;h, &amp;color_depth, accept_windowed);
   </pre> <h2>RETURN VALUE</h2>
<p>Returns a bitfield describing the graphics mode type.</p>
 <h2>SEE ALSO</h2>
<p><b>gfx_mode_select_filter</b>(3alleg4), <b>get_gfx_mode</b>(3alleg4), <b>set_gfx_mode</b>(3alleg4), <b>is_windowed_mode</b>(3alleg4)</p>
