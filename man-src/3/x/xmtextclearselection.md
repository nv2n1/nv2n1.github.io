---
title: "xmtextclearselection(3)"
name: "xmtextclearselection"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextclearselection/"
description: "XmTextClearSelection – A Text function that clears the primary selection \"XmTextClearSelection\" \"Text functions\" \"XmTextClearSelection\""
---

<p><b>XmTextClearSelection</b> – A Text function that clears the primary selection &quot;XmTextClearSelection&quot; &quot;Text functions&quot; &quot;XmTextClearSelection&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
void XmTextClearSelection(
Widget widget,
Time time);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextClearSelection</b> clears the primary selection in the Text widget.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID.</dd> 
<dt><i>time</i></dt> 
<dd>Specifies the server time at which the selection value is desired. This should be the time of the event that triggered this request. One source of a valid time stamp is the function <b>XtLastTimestampProcessed()</b>.</dd>
</dl>
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p>
