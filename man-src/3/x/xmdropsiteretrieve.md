---
title: "xmdropsiteretrieve(3)"
name: "xmdropsiteretrieve"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdropsiteretrieve/"
description: "XmDropSiteRetrieve – A Drag and Drop function that retrieves resource values set on a drop site \"XmDropSiteRetrieve\" \"Drag and Drop functions\" \"XmDropSiteRetrieve\""
---

<p><b>XmDropSiteRetrieve</b> – A Drag and Drop function that retrieves resource values set on a drop site &quot;XmDropSiteRetrieve&quot; &quot;Drag and Drop functions&quot; &quot;XmDropSiteRetrieve&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DragDrop.h&gt;
void XmDropSiteRetrieve(
Widget widget,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDropSiteRetrieve</b> extracts values for the given resources from the drop site specified by <i>widget</i>. An initiator can also obtain information about the current drop site by passing the associated DragContext widget as the <i>widget</i> parameter to this routine. The initiator can retrieve all of the drop site resources except <b>XmNdragProc</b> and <b>XmNdropProc</b> using this method.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the widget that encloses the drop site.</dd> 
<dt><i>arglist</i></dt> 
<dd>Specifies the argument list.</dd> 
<dt><i>argcount</i></dt> 
<dd>Specifies the number of attribute/value pairs in the argument list (<i>arglist</i>).</dd>
</dl>
<p>For a complete definition of DropSite and its associated resources, see <b><a href="/docs/linux/man/3-xmdropsite/">XmDropSite</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdropsite/">XmDropSite</a></b>(3) and <b><a href="/docs/linux/man/3-xmdropsiteupdate/">XmDropSiteUpdate</a></b>(3).</p>
