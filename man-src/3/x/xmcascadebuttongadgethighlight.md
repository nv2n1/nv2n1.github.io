---
title: "xmcascadebuttongadgethighlight(3)"
name: "xmcascadebuttongadgethighlight"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcascadebuttongadgethighlight/"
description: "XmCascadeButtonGadgetHighlight – A CascadeButtonGadget function that sets the highlight state \"XmCascadeButtonGadget\\%Highlight\" \"CascadeButtonGadget functions\" \"XmCascadeButtonGadget\\%Highlight\""
---

<p><b>XmCascadeButtonGadgetHighlight</b> – A CascadeButtonGadget function that sets the highlight state &quot;XmCascadeButtonGadget\%Highlight&quot; &quot;CascadeButtonGadget functions&quot; &quot;XmCascadeButtonGadget\%Highlight&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/CascadeBG.h&gt;
void XmCascadeButtonGadgetHighlight(
Widget cascadeButtonGadget,
Boolean highlight);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCascadeButtonGadgetHighlight</b> either draws or erases the shadow highlight around the CascadeButtonGadget.</p>
<dl> 
<dt><i>cascadeButtonGadget</i></dt> 
<dd>Specifies the CascadeButtonGadget to be highlighted or unhighlighted</dd> 
<dt><i>highlight</i></dt> 
<dd>Specifies whether to highlight (True) or to unhighlight (False)</dd>
</dl>
<p>For a complete definition of CascadeButtonGadget and its associated resources, see <b><a href="/docs/linux/man/3-xmcascadebuttongadget/">XmCascadeButtonGadget</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcascadebutton/">XmCascadeButton</a></b>(3), <b><a href="/docs/linux/man/3-xmcascadebuttongadget/">XmCascadeButtonGadget</a></b>(3), and <b><a href="/docs/linux/man/3-xmcascadebuttonhighlight/">XmCascadeButtonHighlight</a></b>(3).</p>
