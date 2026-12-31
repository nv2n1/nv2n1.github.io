---
title: "xmrenditionretrieve(3)"
name: "xmrenditionretrieve"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmrenditionretrieve/"
description: "XmRenditionRetrieve – A convenience function that retrieves rendition resources \"XmRenditionRetrieve\""
---

<p><b>XmRenditionRetrieve</b> – A convenience function that retrieves rendition resources &quot;XmRenditionRetrieve&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
void XmRenditionRetrieve(
XmRendition rendition,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmRenditionRetrieve</b> extracts values for the given resources (<i>arglist</i>) from the specified rendition. Note that the function returns the actual values of the resources, not copies. Therefore it is necessary to copy before modifying any resource whose value is an address. This will include such resources as <b>XmNfontName</b>, <b>XmNfont</b>, and <b>XmNtabList</b>.</p>
<dl> 
<dt><i>rendition</i></dt> 
<dd>Specifies the rendition.</dd> 
<dt><i>arglist</i></dt> 
<dd>Specifies the argument list.</dd> 
<dt><i>argcount</i></dt> 
<dd>Specifies the number of attribute/value pairs in the argument list (<i>arglist</i>).</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmrendition/">XmRendition</a></b>(3) and <b><a href="/docs/linux/man/3-xmtablistcopy/">XmTabListCopy</a></b>(3).</p>
