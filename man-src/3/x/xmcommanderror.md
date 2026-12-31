---
title: "xmcommanderror(3)"
name: "xmcommanderror"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcommanderror/"
description: "XmCommandError – A Command function that displays an error message \"XmCommandError\" \"Command functions\" \"XmCommandError\""
---

<p><b>XmCommandError</b> – A Command function that displays an error message &quot;XmCommandError&quot; &quot;Command functions&quot; &quot;XmCommandError&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Command.h&gt;
void XmCommandError(
Widget widget,
XmString error);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCommandError</b> displays an error message in the history area of the Command widget. The <b>XmString</b> error is displayed until the next command entered occurs.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Command widget ID</dd> 
<dt><i>error</i></dt> 
<dd>Specifies the passed <b>XmString</b></dd>
</dl>
<p>For a complete definition of Command and its associated resources, see <b><a href="/docs/linux/man/3-xmcommand/">XmCommand</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcommand/">XmCommand</a></b>(3).</p>
