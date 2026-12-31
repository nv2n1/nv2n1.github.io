---
title: "xmscalesetvalue(3)"
name: "xmscalesetvalue"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmscalesetvalue/"
description: "XmScaleSetValue – A Scale function that sets a slider value \"XmScaleSetValue\" \"Scale functions\" \"XmScaleSetValue\""
---

<p><b>XmScaleSetValue</b> – A Scale function that sets a slider value &quot;XmScaleSetValue&quot; &quot;Scale functions&quot; &quot;XmScaleSetValue&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Scale.h&gt;
void XmScaleSetValue(
Widget widget,
int value);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmScaleSetValue</b> sets the slider <i>value</i> within the Scale widget.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the Scale widget ID.</dd> 
<dt><i>value</i></dt> 
<dd>Specifies the slider position along the scale. This sets the <b>XmNvalue</b> resource.</dd>
</dl>
<p>For a complete definition of Scale and its associated resources, see <b><a href="/docs/linux/man/3-xmscale/">XmScale</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmscale/">XmScale</a></b>(3).</p>
