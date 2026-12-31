---
title: "xmcommandsetvalue(3)"
name: "xmcommandsetvalue"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcommandsetvalue/"
description: "XmCommandSetValue – A Command function that replaces a displayed string \"XmCommandSetValue\" \"Command functions\" \"XmCommandSetValue\""
---

<p><b>XmCommandSetValue</b> – A Command function that replaces a displayed string &quot;XmCommandSetValue&quot; &quot;Command functions&quot; &quot;XmCommandSetValue&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Command.h&gt;
void XmCommandSetValue(
Widget widget,
XmString command);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCommandSetValue</b> replaces the string displayed in the command area of the Command widget with the passed <b>XmString</b>.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Command widget ID</dd> 
<dt><i>command</i></dt> 
<dd>Specifies the passed <b>XmString</b></dd>
</dl>
<p>For a complete definition of Command and its associated resources, see <b><a href="/docs/linux/man/3-xmcommand/">XmCommand</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcommand/">XmCommand</a></b>(3).</p>
