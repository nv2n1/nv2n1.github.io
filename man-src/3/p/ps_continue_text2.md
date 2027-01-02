---
title: "PS_continue_text2(3)"
name: "ps_continue_text2"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_continue_text2/"
description: "PS_continue_text2 – Continue text in next line"
---

<p>PS_continue_text2 – Continue text in next line</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_continue_text2(PSDoc *psdoc, char *text, int xlen)</code></pre><h2>DESCRIPTION</h2>
<p>Output a text one line below the last outputed line. The line spacing is taken from the value &quot;leading&quot; which must be set with <b>PS_set_value(3)</b> in points. The actual position of the text is determined by the values &quot;textx&quot; and &quot;texty&quot; which can be requested with <b>PS_get_value(3)</b></p>
<p>No more than <b>xlen</b> characters will be shown.</p> <h2>SEE ALSO</h2>
<p>PS_continue_text(3), PS_show2(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
