---
title: "xmrenditioncreate(3)"
name: "xmrenditioncreate"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmrenditioncreate/"
description: "XmRenditionCreate – A convenience function that creates a rendition \"XmRenditionCreate\""
---

<p><b>XmRenditionCreate</b> – A convenience function that creates a rendition &quot;XmRenditionCreate&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmRendition XmRenditionCreate(
Widget widget,
XmStringTag tag,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmRenditionCreate</b> creates a rendition whose resources are set to the values specified in <i>arglist</i>. Default values are assigned to resources that are not specified.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the widget used for deriving any necessary information for creating the rendition. In particular, the X display of <i>widget</i> will be used for loading fonts.</dd> 
<dt><i>tag</i></dt> 
<dd>Specifies the tag for the rendition. (This will become the <b>XmNtag</b> resource for the rendition.)</dd> 
<dt><i>arglist</i></dt> 
<dd>Specifies the argument list.</dd> 
<dt><i>argcount</i></dt> 
<dd>Specifies the number of attribute/value pairs in the argument list (<i>arglist</i>).</dd>
</dl> <h2>RETURN</h2>
<p>Returns the created rendition. The function allocates space to hold the returned rendition. The application is responsible for managing this allocated space. The application can recover this allocated space by calling <b>XmRenditionFree</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmrendition/">XmRendition</a></b>(3) and <b><a href="/docs/linux/man/3-xmrenditionfree/">XmRenditionFree</a></b>(3).</p>
