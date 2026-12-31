---
title: "xmparsetablefree(3)"
name: "xmparsetablefree"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmparsetablefree/"
description: "XmParseTableFree – A compound string function that recovers memory \"XmParseTableFree\" \"compound string functions\" \"XmParseTableFree\""
---

<p><b>XmParseTableFree</b> – A compound string function that recovers memory &quot;XmParseTableFree&quot; &quot;compound string functions&quot; &quot;XmParseTableFree&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
void XmParseTableFree(
XmParseTable parse_table,
Cardinal count);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmParseTableFree</b> recovers memory used by an <b>XmParseTable</b> and its constituent <b>XmParseMapping</b>s.</p>
<dl> 
<dt><i>parse_table</i></dt> 
<dd>Specifies the parse table to be freed</dd> 
<dt><i>count</i></dt> 
<dd>Specifies the number of parse mappings in the parse table</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmparsetable/">XmParseTable</a></b>(3) and <b><a href="/docs/linux/man/3-xmstring/">XmString</a></b>(3).</p>
