---
title: "xmcommandgetchild(3)"
name: "xmcommandgetchild"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcommandgetchild/"
description: "XmCommandGetChild – A Command function that is used to access a component \"XmCommandGetChild\" \"Command functions\" \"XmCommandGetChild\""
---

<p><b>XmCommandGetChild</b> – A Command function that is used to access a component &quot;XmCommandGetChild&quot; &quot;Command functions&quot; &quot;XmCommandGetChild&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Command.h&gt;
Widget XmCommandGetChild(
Widget widget,
unsigned char child);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCommandGetChild</b> is used to access a component within a Command. The parameters given to the function are the Command widget and a value indicating which component to access.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Command widget ID.</dd> 
<dt><i>child</i></dt> 
<dd>Specifies a component within the Command. The following values are legal for this parameter:</dd>
</dl> <dl> 
<dt> •</dt> 
<dd><b>XmDIALOG_COMMAND_TEXT</b></dd> 
<dt> •</dt> 
<dd><b>XmDIALOG_PROMPT_LABEL</b></dd> 
<dt> •</dt> 
<dd><b>XmDIALOG_HISTORY_LIST</b></dd> 
<dt> •</dt> 
<dd><b>XmDIALOG_WORK_AREA</b></dd>
</dl> <p>For a complete definition of Command and its associated resources, see <b><a href="/docs/linux/man/3-xmcommand/">XmCommand</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the widget ID of the specified Command component. An application should not assume that the returned widget will be of any particular class.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcommand/">XmCommand</a></b>(3).</p>
