---
title: "xmimsetxic(3)"
name: "xmimsetxic"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmimsetxic/"
description: "XmImSetXIC – An input manager function that registers an existing XIC with a widget \"XmImSetXIC\" \"input manager functions\" \"XmImSetXIC\""
---

<p><b>XmImSetXIC</b> – An input manager function that registers an existing XIC with a widget &quot;XmImSetXIC&quot; &quot;input manager functions&quot; &quot;XmImSetXIC&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/XmIm.h&gt;
XIC XmImSetXIC(
Widget widget,
XIC xic);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmImSetXIC</b> registers the specified X Input Context (XIC) with <i>widget</i>. Any existing XIC registered for <i>widget</i> is unregistered. The new XIC registered for <i>widget</i> is returned.</p>
<p>If <i>xic</i> was not created by <b>XmImGetXIC</b> or <b>XmImRegister</b>, it will not be subject to closing activities when it has no widgets registered with it.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of a widget for which a new Input Context is to be registered.</dd> 
<dt><i>xic</i></dt> 
<dd>Specifies the Input Context to be registered with the widget. If <i>xic</i> is NULL, the function returns the current <b>XIC</b> used by <i>widget</i>.</dd>
</dl> <h2>RETURN</h2>
<p>Returns the new XIC registered for <i>widget</i>. The application is responsible for freeing the returned XIC. To free the XIC, call <b>XmImFreeXIC</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmimgetxic/">XmImGetXIC</a></b>(3) and <b><a href="/docs/linux/man/3-xmimfreexic/">XmImFreeXIC</a></b>(3).</p>
