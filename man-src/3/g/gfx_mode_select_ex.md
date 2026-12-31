---

title: "gfx_mode_select_ex(3)"
name: "gfx_mode_select_ex"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gfx_mode_select_ex/"
description: "gfx_mode_select_ex – Extended version of the graphics mode selection dialog. Allegro game programming library."
---

<p>gfx_mode_select_ex – Extended version of the graphics mode selection dialog. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int gfx_mode_select_ex(int *card, int *w, int *h, int *color_depth);</code></pre><h2>DESCRIPTION</h2>
<p>Extended version of the graphics mode selection dialog, which also allows the user to select the color depth.</p>
<p>As with gfx_mode_select, the values stored at the addresses passed to the function will be used as suggestions for the initial selections in the dialog, defaulting to the first entry in each list if the values are not found. Initialize the data stored at the addresses passed to the function to the value of 0 or -1 if you want to ensure that the initial selection for each list will be the first entry.</p>
<p>If the dialog is OK'd, it stores the selections at the addresses passed to the function.</p> <h2>RETURN VALUE</h2>
<p>See the gfx_mode_select_filter function for the return values.</p>
 <h2>SEE ALSO</h2>
<p><b>gfx_mode_select</b>(3alleg4), <b>gfx_mode_select_filter</b>(3alleg4), <b>set_color_depth</b>(3alleg4), <b>set_gfx_mode</b>(3alleg4), <b>gui_fg_color</b>(3alleg4), <b>ex3d</b>(3alleg4), <b>exscn3d</b>(3alleg4), <b>exswitch</b>(3alleg4), <b>exupdate</b>(3alleg4), <b>exzbuf</b>(3alleg4)</p>
