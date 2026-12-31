---
title: "xmtextenableredisplay(3)"
name: "xmtextenableredisplay"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextenableredisplay/"
description: "XmTextEnableRedisplay – A Text function that forces the visual update of a Text widget \"XmTextEnableRedisplay\" \"Text functions\" \"XmTextEnableRedisplay\""
---

<p><b>XmTextEnableRedisplay</b> – A Text function that forces the visual update of a Text widget &quot;XmTextEnableRedisplay&quot; &quot;Text functions&quot; &quot;XmTextEnableRedisplay&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
void XmTextEnableRedisplay(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTextEnableRedisplay</b> is used in conjunction with <b>XmTextDisableRedisplay</b>, which suppresses visual update of the Text widget. When <b>XmTextEnableRedisplay</b> is called, it determines if any visual attributes have been set or modified for the specified widget since <b>XmTextDisableRedisplay</b> was called. If so, it forces the widget to update its visual display for all of the intervening changes. Any subsequent changes that affect visual appearance cause the widget to update its visual display. This function also causes the insertion cursor, which is not shown while redisplay is disabled, to be restored.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Text widget ID</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtextdisableredisplay/">XmTextDisableRedisplay</a></b>(3).</p>
