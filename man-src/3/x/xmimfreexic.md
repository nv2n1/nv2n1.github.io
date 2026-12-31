---
title: "xmimfreexic(3)"
name: "xmimfreexic"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmimfreexic/"
description: "XmImFreeXIC – An input manager function that unregisters widgets for an XIC \"XmImFreeXIC\" \"input manager functions\" \"XmImFreeXIC\""
---

<p><b>XmImFreeXIC</b> – An input manager function that unregisters widgets for an XIC &quot;XmImFreeXIC&quot; &quot;input manager functions&quot; &quot;XmImFreeXIC&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/XmIm.h&gt;
void XmImFreeXIC(
Widget widget,
XIC xic);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmImFreeXIC</b> unregisters all widgets associated with the specified X Input Context (XIC). The specified <i>widget</i> must be associated with the specified <i>xic</i>.</p>
<p>After unregistering the associated widgets, this call frees the <i>xic</i>.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of a widget used to identify the <b>VendorShell</b> and <b>XmDisplay</b> that maintain the widget-XIC registry.</dd> 
<dt><i>xic</i></dt> 
<dd>Specifies the Input Context associated with the widget.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmimgetxic/">XmImGetXIC</a></b>(3) and <b><a href="/docs/linux/man/3-xmimsetxic/">XmImSetXIC</a></b>(3).</p>
