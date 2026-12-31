---
title: "xmimregister(3)"
name: "xmimregister"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmimregister/"
description: "XmImRegister – An input manager function that registers a widget with an input manager \"XmImRegister\" \"input manager functions\" \"XmImRegister\""
---

<p><b>XmImRegister</b> – An input manager function that registers a widget with an input manager &quot;XmImRegister&quot; &quot;input manager functions&quot; &quot;XmImRegister&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/XmIm.h&gt;
void XmImRegister(
Widget widget,
unsigned int reserved);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmImRegister</b> registers a widget with its input manager. This adds the specified widget to a list of widgets that are supported by the input manager for an input method. If an input method has not been opened by a previous call to <b>XmImRegister</b>, the first time this routine is called it opens an input method using the <b>XmNinputMethod</b> resource for the VendorShell. If the <b>XmNinputMethod</b> is NULL, an input method is opened using the current locale.</p>
<p>If an input method cannot be opened in the current locale, <b>XLookupString</b> provides input processing.</p>
<p>The application is responsible for unregistering a widget by calling <b>XmImUnregister</b>.</p>
<p>Note that the Text, TextField, and List widgets already call the <b>XmImRegister</b> function internally. You should not call this function for these widgets before calling <b>XmImUnregister</b> first.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the widget to be registered.</dd> 
<dt><i>reserved</i></dt> 
<dd>This argument is not used in the current release of Motif. The value should always be 0 (zero).</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmimgetxim/">XmImGetXIM</a></b>(3), <b><a href="/docs/linux/man/3-xmimmblookupstring/">XmImMbLookupString</a></b>(3), and <b><a href="/docs/linux/man/3-xmimunregister/">XmImUnregister</a></b>(3).</p>
