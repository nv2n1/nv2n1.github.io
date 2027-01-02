---
title: "PS_set_value(3)"
name: "ps_set_value"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_set_value/"
description: "PS_set_value – Sets certain values"
---

<p>PS_set_value – Sets certain values</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
int PS_set_value(PSDoc *psdoc, char *name, float value)</code></pre><h2>DESCRIPTION</h2>
<p>Sets several values which are used by many functions. Parameters are by definition float values.</p>
<dl> 
<dt>textrendering</dt> 
<dd>The way how text is shown.</dd> 
<dt>textx</dt> 
<dd>The x coordinate for text output.</dd> 
<dt>texty</dt> 
<dd>The y coordinate for text output.</dd> 
<dt>wordspacing</dt> 
<dd>The distance between words relativ to the width of a space.</dd> 
<dt>leading</dt> 
<dd>The distance between lines in pixels.</dd>
</dl> <h2>SEE ALSO</h2>
<p>PS_get_value(3), PS_set_parameter(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
