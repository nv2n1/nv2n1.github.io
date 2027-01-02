---
title: "PS_continue_text(3)"
name: "ps_continue_text"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_continue_text/"
description: "PS_continue_text – Continue text in next line"
---

<p>PS_continue_text – Continue text in next line</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_continue_text(PSDoc *psdoc, char *text)</code></pre><h2>DESCRIPTION</h2>
<p>Output a text one line below the last outputed line. The text must be null terminated. The line spacing is taken from the value &quot;leading&quot; which must be set with <b>PS_set_value(3)</b> in points. The actual position of the text is determined by the values &quot;textx&quot; and &quot;texty&quot; which can be requested with <b>PS_get_value(3)</b></p> <h2>SEE ALSO</h2>
<p>PS_continue_text2(3), PS_show(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann &lt;uwe@steinmann.cx&gt;.</p>
