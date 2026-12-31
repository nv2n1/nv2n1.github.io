---
title: "xmdropsiteregister(3)"
name: "xmdropsiteregister"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdropsiteregister/"
description: "XmDropSiteRegister – A Drag and Drop function that identifies a drop site and assigns resources that specify its behavior \"XmDropSiteRegister\" \"Drag and Drop functions\" \"XmDropSiteRegister\" \"register functions\"..."
---

<p><b>XmDropSiteRegister</b> – A Drag and Drop function that identifies a drop site and assigns resources that specify its behavior &quot;XmDropSiteRegister&quot; &quot;Drag and Drop functions&quot; &quot;XmDropSiteRegister&quot; &quot;register functions&quot; &quot;XmDropSiteRegister&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DragDrop.h&gt;
void XmDropSiteRegister(
Widget widget,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDropSiteRegister</b> identifies the specified widget or gadget as a drop site and sets resource values that define the drop site's behavior. The routine assigns default values to any resources that are not specified in the argument list. The toolkit generates a warning message if a drop site is registered with <b>XmNdropSiteActivity</b> set to <b>XmDROP_SITE_ACTIVE</b> and the <b>XmNdropProc</b> resource is NULL.</p>
<p>If the drop site is a descendant of a widget that is registered as a drop site, the <b>XmNdropSiteType</b> resource of the ancestor drop site must be specified as <b>XmDROP_SITE_COMPOSITE</b>. The ancestor must be registered before the descendant. The drop site is stacked above all other sibling drop sites already registered.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the widget to be registered.</dd> 
<dt><i>arglist</i></dt> 
<dd>Specifies the argument list.</dd> 
<dt><i>argcount</i></dt> 
<dd>Specifies the number of attribute/value pairs in the argument list (<i>arglist</i>).</dd>
</dl>
<p>For a complete definition of DropSite and its associated resources, see <b><a href="/docs/linux/man/3-xmdropsite/">XmDropSite</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdisplay/">XmDisplay</a></b>(3), <b><a href="/docs/linux/man/3-xmdropsite/">XmDropSite</a></b>(3), <b><a href="/docs/linux/man/3-xmdropsiteendupdate/">XmDropSiteEndUpdate</a></b>(3), <b><a href="/docs/linux/man/3-xmdropsitestartupdate/">XmDropSiteStartUpdate</a></b>(3), <b><a href="/docs/linux/man/3-xmdropsiteupdate/">XmDropSiteUpdate</a></b>(3), <b><a href="/docs/linux/man/3-xmdropsiteunregister/">XmDropSiteUnregister</a></b>(3), and <b><a href="/docs/linux/man/3-xmscreen/">XmScreen</a></b>(3).</p>
