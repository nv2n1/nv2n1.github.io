---

title: "gfx_mode_select_filter(3)"
name: "gfx_mode_select_filter"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfx_mode_select_filter/"
description: "gfx_mode_select_filter – Even more extended version of the graphics mode selection dialog. Allegro game programming library."
---

<p>gfx_mode_select_filter – Even more extended version of the graphics mode selection dialog. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int gfx_mode_select_filter(int *card, int *w, int *h, int *color_depth, int (*filter)(int, int, int, int));</code></pre><h2>DESCRIPTION</h2>
<p>Even more extended version of the graphics mode selection dialog, which allows the programmer to customize the contents of the dialog and the user to select the color depth as well as the resolution and hardware driver. `filter' will be passed (card, w, h, color_depth) quadruplets and must return 0 to let the specified quadruplet be added to the list of displayed modes.</p>
<p>As with gfx_mode_select, the values stored at the addresses passed to the function will be used as suggestions for the initial selections in the dialog, defaulting to the first entry in each list if the values are not found. Initialize the data stored at the addresses passed to the function to the value of 0 or -1 if you want to ensure that the initial selection for each list will be the first entry.</p>
<p>If the dialog is OK'd, it stores the selections at the addresses passed to the function.</p>
<p>Example usage :</p>

<pre>   ret = gfx_mode_select_filter(&amp;card, &amp;w, &amp;h, &amp;color_depth, user_filter);
   if (ret) {/* User okayed dialog or user_filter removed all modes */
      if (card == GFX_NONE) {
         // No modes available
         *card = 0;/* Make sure not to leave *card == GFX_NONE */
         return -1;
      }
      /* Handle changing to new mode here... */
      
   } else {/* User cancelled dialog or there was an error (unlikely) */
      if (card == GFX_NONE) {
         /* Error, probably out of memory */
         *card = 0;/* Make sure not to leave *card == GFX_NONE */
         return -2;
      }
      /* Carry on in current graphics mode if that is acceptable */
   }
   </pre> <h2>RETURN VALUE</h2>
<p>Returns zero if the user cancelled the dialog or an error occurred. In the case of an error then *card is assigned the value GFX_NONE. The functions return non-zero if the user made a selection OR if all the modes were filtered out. In the case that all of the modes were filtered out, then *card is assigned the value GFX_NONE. This means you should NOT initialize the *card to the value of GFX_NONE, as it could interfere with determining the proper return value.</p>
 <h2>SEE ALSO</h2>
<p><b>gfx_mode_select</b>(3alleg4), <b>gfx_mode_select_ex</b>(3alleg4), <b>set_color_depth</b>(3alleg4), <b>set_gfx_mode</b>(3alleg4), <b>gui_fg_color</b>(3alleg4)</p>
