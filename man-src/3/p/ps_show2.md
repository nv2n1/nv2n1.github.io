---
title: "PS_show2(3)"
name: "ps_show2"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_show2/"
description: "PS_show2 – Output text with given length"
---

<p>PS_show2 – Output text with given length</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_show2(PSDoc *psdoc, char *text, int xlen)</code></pre><h2>DESCRIPTION</h2>
<p>Output a text at the current text position. No more than <b>xlen</b> chars will be shown. The function will issue an error if no font was set before with PS_setfont(3).</p>
<p>PS_show2() evaluates the following parameters and values as set by PS_set_parameter(3) and PS_set_value(3).</p>
<dl> 
<dt>textx</dt> 
<dd>The x coordinate for text output.</dd> 
<dt>texty</dt> 
<dd>The y coordinate for text output.</dd> 
<dt>charspacing (value)</dt> 
<dd>Distance between two consecutive glyphs. If this value is unequal to zero then all ligatures will be resolved. Values less than zero are allowed.  </dd> 
<dt>kerning (parameter)</dt> 
<dd>Setting this parameter to `false' will turn off kerning. Kerning is turned on by default.  </dd> 
<dt>ligatures (parameter)</dt> 
<dd>Setting this parameter to `false' will turn off the use of ligatures. Ligatures are turned on by default.  </dd> 
<dt>underline (parameter)</dt> 
<dd>Setting this parameter to `true' will turn on underlining. Underlining is turned off by default.  </dd> 
<dt>overline (parameter)</dt> 
<dd>Setting this parameter to `true' will turn on overlining. Overlining is turned off by default.  </dd> 
<dt>strikeout (parameter)</dt> 
<dd>Setting this parameter to `true' will turn on striking out. Striking out is turned off by default.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>PS_show(3), PS_continue_text2(3), PS_setfont(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
