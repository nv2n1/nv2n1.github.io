---

title: "gfx_mode_select(3)"
name: "gfx_mode_select"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfx_mode_select/"
description: "gfx_mode_select – Displays the Allegro graphics mode selection dialog."
---

<p>gfx_mode_select – Displays the Allegro graphics mode selection dialog.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int gfx_mode_select(int *card, int *w, int *h);</code></pre><h2>DESCRIPTION</h2>
<p>Displays the Allegro graphics mode selection dialog, which allows the user to select a screen mode and graphics card.</p>
<p>The initial values at the addresses provided by card, w, and h are used as the default selections in the dialog if they are found in the driver and mode lists. If they are not found then the initial selections will be the first in each list. If you wish to ensure that the initial selection is always the first entry, then initialize the data at the addresses passed to the function to the value of 0 or -1.</p>
<p>If the dialog is OK'd, it stores the selections at the addresses passed to the function.</p> <h2>RETURN VALUE</h2>
<p>See the gfx_mode_select_filter function for the return values.</p>
 <h2>SEE ALSO</h2>
<p><b>gfx_mode_select_ex</b>(3alleg4), <b>gfx_mode_select_filter</b>(3alleg4), <b>set_gfx_mode</b>(3alleg4), <b>gui_fg_color</b>(3alleg4)</p>
