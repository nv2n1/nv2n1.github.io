---
title: "atFileClassExt(3)"
name: "atfileclassext"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atfileclassext/"
description: "atFileClassExt, atIsDerived – ASO class handling"
---

<p>atFileClassExt, atIsDerived – ASO class handling</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;atfs.h&gt;
#include &lt;atfstk.h&gt;
char* atFileClassExt (Af_key *aso);
int atIsDerived (Af_key *aso);</code></pre><h2>DESCRIPTION</h2>
<p><i>atFileClassExt</i> returns a short string (one or two characters long), visualizing the attributed software objects (<i>aso</i>) class. This is a superset of the file class symbols added to filenames by the <i>ls -F</i> command.</p>
<dl> 
<dt><b>/</b></dt> 
<dd>Directory.</dd> 
<dt><b>@</b></dt> 
<dd>Symbolic Link.</dd> 
<dt><b>=</b></dt> 
<dd>Socket.</dd> 
<dt><b>*</b></dt> 
<dd>Executable.</dd> 
<dt><b>$</b></dt> 
<dd>Derived.</dd> 
<dt><b>^</b></dt> 
<dd>Locked.</dd>
</dl>
<p>Some combinations are possible. In espacially the circumflex (^) may be combined with any other symbol, resulting in a two letter string.</p>
<p><i>atIsDerived</i> checks whether the denoted <i>aso</i> is in a derived object cache (return value TRUE) or not (return value FALSE).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ls/">ls</a>(1)</p>
