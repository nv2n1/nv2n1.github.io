---
title: "xmtextsetaddmode(3)"
name: "xmtextsetaddmode"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextsetaddmode/"
description: "XmTextSetAddMode – A Text function that sets the state of Add mode \"XmTextSetAddMode\" \"Text functions\" \"XmTextSetAddMode\""
---

<p><b>XmTextSetAddMode</b> – A Text function that sets the state of Add mode &quot;XmTextSetAddMode&quot; &quot;Text functions&quot; &quot;XmTextSetAddMode&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
void XmTextSetAddMode(
Widget widget,
Boolean state);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextSetAddMode</b> controls whether or not the Text widget is in Add mode. When the widget is in Add mode, the insert cursor can be moved without disturbing the primary selection.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID</dd> 
<dt><i>state</i></dt> 
<dd>Specifies whether or not the widget is in Add mode. A value of True turns on Add mode; a value of False turns off Add mode.</dd>
</dl>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p>
