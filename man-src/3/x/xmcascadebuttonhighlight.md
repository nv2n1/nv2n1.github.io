---
title: "xmcascadebuttonhighlight(3)"
name: "xmcascadebuttonhighlight"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcascadebuttonhighlight/"
description: "XmCascadeButtonHighlight – A CascadeButton and CascadeButtonGadget function that sets the highlight state \"XmCascadeButtonHighlight\" \"CascadeButton functions\" \"XmCascadeButtonHighlight\""
---

<p><b>XmCascadeButtonHighlight</b> – A CascadeButton and CascadeButtonGadget function that sets the highlight state &quot;XmCascadeButtonHighlight&quot; &quot;CascadeButton functions&quot; &quot;XmCascadeButtonHighlight&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/CascadeB.h&gt;
#include &lt;Xm/CascadeBG.h&gt;
void XmCascadeButtonHighlight(
Widget cascadeButton,
Boolean highlight);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCascadeButtonHighlight</b> either draws or erases the shadow highlight around the CascadeButton or the CascadeButtonGadget.</p>
<dl> 
<dt><i>cascadeButton</i></dt> 
<dd>Specifies the CascadeButton or CascadeButtonGadget to be highlighted or unhighlighted</dd> 
<dt><i>highlight</i></dt> 
<dd>Specifies whether to highlight (True) or to unhighlight (False)</dd>
</dl>
<p>For a complete definition of CascadeButton or CascadeButtonGadget and their associated resources, see <b><a href="/docs/linux/man/3-xmcascadebutton/">XmCascadeButton</a></b>(3) or <b><a href="/docs/linux/man/3-xmcascadebuttongadget/">XmCascadeButtonGadget</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcascadebutton/">XmCascadeButton</a></b>(3), <b><a href="/docs/linux/man/3-xmcascadebuttongadget/">XmCascadeButtonGadget</a></b>(3) and <b><a href="/docs/linux/man/3-xmcascadebuttongadgethighlight/">XmCascadeButtonGadgetHighlight</a></b>(3).</p>
