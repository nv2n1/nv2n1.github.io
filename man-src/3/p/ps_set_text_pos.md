---
title: "PS_set_text_pos(3)"
name: "ps_set_text_pos"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_set_text_pos/"
description: "PS_set_text_pos – Sets position for text output"
---

<p>PS_set_text_pos – Sets position for text output</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
int PS_set_text_pos(PSDoc *psdoc, float x, float y)</code></pre><h2>DESCRIPTION</h2>
<p>Set the postion for the next text output. You may alternatively set the x and y value separately by calling PS_set_value(3) and choosing 'textx' respectively 'texty' as the value name.</p> <h2>SEE ALSO</h2>
<p>PS_show(3), PS_show2(3), PS_set_parameter(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
