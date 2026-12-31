---
title: "xmimgetxic(3)"
name: "xmimgetxic"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmimgetxic/"
description: "XmImGetXIC – An input manager function that obtains an XIC for a widget \"XmImGetXIC\" \"input manager functions\" \"XmImGetXIC\""
---

<p><b>XmImGetXIC</b> – An input manager function that obtains an XIC for a widget &quot;XmImGetXIC&quot; &quot;input manager functions&quot; &quot;XmImGetXIC&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/XmIm.h&gt;
XIC XmImGetXIC(
Widget widget,
XmInputPolicy input_policy,
ArgList args,
Cardinal num_args);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmImGetXIC</b> creates and registers an X Input Context (XIC) with the specified arguments for <i>widget</i>. If <b>XmINHERIT_POLICY</b> is specified for <i>input_policy</i>, a new XIC will be created only if required to by the arguments or by the <b>VendorShell</b> input policy. Any existing XIC registered with <i>widget</i> is unregistered.</p>
<p>Refer to the <b>VendorShell</b> reference page for further details.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of a widget for which an Input Context is to be created.</dd> 
<dt><i>input_policy</i></dt> 
<dd>Specifies the type of input policy. It accepts the following values:</dd>
</dl> <dl> 
<dt><b>XmINHERIT_POLICY</b></dt> 
<dd>Inherits the policy from <b>VendorShell</b>.</dd> 
<dt><b>XmPER_WIDGET</b></dt> 
<dd>Creates a new XIC for this widget.</dd> 
<dt><b>XmPER_SHELL</b></dt> 
<dd>Creates a new XIC for the shell, if needed.</dd>
</dl> <dl> 
<dt><i>args</i></dt> 
<dd>Specifies an <b>XtArgList</b> parameter to use for creating the XIC.</dd> 
<dt><i>num_args</i></dt> 
<dd>Specifies the number of arguments in the <i>args</i> parameter.</dd>
</dl> <h2>RETURN</h2>
<p>Returns the created XIC. The application is responsible for freeing the returned XIC by calling <b>XmImFreeXIC</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmimsetxic/">XmImSetXIC</a></b>(3) and <b><a href="/docs/linux/man/3-xmimfreexic/">XmImFreeXIC</a></b>(3).</p>
