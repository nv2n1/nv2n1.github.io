---
title: "xmcommandappendvalue(3)"
name: "xmcommandappendvalue"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcommandappendvalue/"
description: "XmCommandAppendValue – A Command function that appends the passed XmString to the end of the string displayed in the command area of the widget \"XmCommandAppendValue\" \"Command functions\" \"XmCommandAppendValue\""
---

<p><b>XmCommandAppendValue</b> – A Command function that appends the passed XmString to the end of the string displayed in the command area of the widget &quot;XmCommandAppendValue&quot; &quot;Command functions&quot; &quot;XmCommandAppendValue&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Command.h&gt;
void XmCommandAppendValue(
Widget widget,
XmString command);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCommandAppendValue</b> appends the passed <b>XmString</b> to the end of the string displayed in the command area of the Command widget.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Command widget ID</dd> 
<dt><i>command</i></dt> 
<dd>Specifies the passed <b>XmString</b></dd>
</dl>
<p>For a complete definition of Command and its associated resources, see <b><a href="/docs/linux/man/3-xmcommand/">XmCommand</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcommand/">XmCommand</a></b>(3).</p>
