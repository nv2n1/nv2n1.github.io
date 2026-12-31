---
title: "xmscalegetvalue(3)"
name: "xmscalegetvalue"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmscalegetvalue/"
description: "XmScaleGetValue – A Scale function that returns the current slider position \"XmScaleGetValue\" \"Scale functions\" \"XmScaleGetValue\""
---

<p><b>XmScaleGetValue</b> – A Scale function that returns the current slider position &quot;XmScaleGetValue&quot; &quot;Scale functions&quot; &quot;XmScaleGetValue&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Scale.h&gt;
void XmScaleGetValue(
Widget widget,
int * value_return);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmScaleGetValue</b> returns the current slider position value displayed in the scale.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Scale widget ID</dd> 
<dt><i>value_return</i></dt> 
<dd>Returns the current slider position value</dd>
</dl>
<p>For a complete definition of Scale and its associated resources, see <b><a href="/docs/linux/man/3-xmscale/">XmScale</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmscale/">XmScale</a></b>(3).</p>
