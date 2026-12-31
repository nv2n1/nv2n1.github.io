---
title: "xmtextdisableredisplay(3)"
name: "xmtextdisableredisplay"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextdisableredisplay/"
description: "XmTextDisableRedisplay – A Text function that temporarily prevents visual update of the Text widget \"XmTextDisableRedisplay\" \"Text functions\" \"XmTextDisableRedisplay\""
---

<p><b>XmTextDisableRedisplay</b> – A Text function that temporarily prevents visual update of the Text widget &quot;XmTextDisableRedisplay&quot; &quot;Text functions&quot; &quot;XmTextDisableRedisplay&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
void XmTextDisableRedisplay(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextDisableRedisplay</b> prevents redisplay of the specified Text widget even though its visual attributes have been modified. The visual appearance of the widget remains unchanged until <b>XmTextEnableRedisplay</b> is called, although the insertion cursor is not displayed. This allows an application to make multiple changes to the widget without causing intermediate visual updates.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtextenableredisplay/">XmTextEnableRedisplay</a></b>(3).</p>
