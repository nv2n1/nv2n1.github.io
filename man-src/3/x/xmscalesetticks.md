---
title: "xmscalesetticks(3)"
name: "xmscalesetticks"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmscalesetticks/"
description: "XmScaleSetTicks – A Scale function that controls tick marks \"XmScaleSetTicks\" \"Scale functions\" \"XmScaleSetTicks\""
---

<p><b>XmScaleSetTicks</b> – A Scale function that controls tick marks &quot;XmScaleSetTicks&quot; &quot;Scale functions&quot; &quot;XmScaleSetTicks&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Scale.h&gt;
void XmScaleSetTicks(
Widget scale,
int big_every,
Cardinal num_medium,
Cardinal num_small,
Dimension size_big,
Dimension size_medium,
Dimension size_small);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmScaleSetTicks</b> controls the number, location, and size of the tick marks on a Scale. Each tick mark is a SeparatorGadget oriented perpendicular to the Scale's orientation. For example, if the Scale is oriented horizontally, the tick marks will be oriented vertically.</p>
<p>If you specify tick marks for a Scale and then change the Scale's orientation, you will have to do the following:</p>
<dl> 
<dt> •</dt> 
<dd>Remove all the tick marks. To remove tick marks from a Scale, you must destroy (with <b>XtDestroyChildren</b>) the SeparatorGadget tick marks. The first two children of a Scale are its title and scroll bar, and all additional children are tick marks.</dd> 
<dt> •</dt> 
<dd>Recreate the tick marks by calling <b>XmScaleSetTicks</b>.</dd> 
<dt><i>scale</i></dt> 
<dd>Specifies the Scale widget ID that is getting the tick marks.</dd> 
<dt><i>big_every</i></dt> 
<dd>Specifies the number of scale values between big ticks.</dd> 
<dt><i>num_medium</i></dt> 
<dd>Specifies the number of medium ticks between big values.</dd> 
<dt><i>num_small</i></dt> 
<dd>Specifies the number of small ticks between medium values.</dd> 
<dt><i>size_big</i></dt> 
<dd>Specifies the size (either width or height) of the big ticks.</dd> 
<dt><i>size_medium</i></dt> 
<dd>Specifies the size (either width or height) of the medium ticks.</dd> 
<dt><i>size_small</i></dt> 
<dd>Specifies the size (either width or height) of the small ticks.</dd>
</dl>
<p>For a complete definition of Scale and its associated resources, see <b><a href="/docs/linux/man/3-xmscale/">XmScale</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmscale/">XmScale</a></b>(3).</p>
