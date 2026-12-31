---
title: "xmrenditionupdate(3)"
name: "xmrenditionupdate"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmrenditionupdate/"
description: "XmRenditionUpdate – A convenience function that modifies resources \"XmRenditionUpdate\""
---

<p><b>XmRenditionUpdate</b> – A convenience function that modifies resources &quot;XmRenditionUpdate&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
void XmRenditionUpdate(
XmRendition rendition,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmRenditionUpdate</b> modifies resources in the specified rendition.</p>
<dl> 
<dt><i>rendition</i></dt> 
<dd>Specifies the rendition.</dd> 
<dt><i>arglist</i></dt> 
<dd>Specifies the argument list.</dd> 
<dt><i>argcount</i></dt> 
<dd>Specifies the number of attribute/value pairs in the argument list (<i>arglist</i>).</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmrendition/">XmRendition</a></b>(3).</p>
