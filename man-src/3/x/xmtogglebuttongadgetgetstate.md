---
title: "xmtogglebuttongadgetgetstate(3)"
name: "xmtogglebuttongadgetgetstate"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtogglebuttongadgetgetstate/"
description: "XmToggleButtonGadgetGetState – A ToggleButtonGadget function that obtains the state of a ToggleButtonGadget \"XmToggleButtonGadgetGet\\%State\" \"ToggleButtonGadget functions\" \"XmToggleButtonGadgetGet\\%State\""
---

<p><b>XmToggleButtonGadgetGetState</b> – A ToggleButtonGadget function that obtains the state of a ToggleButtonGadget &quot;XmToggleButtonGadgetGet\%State&quot; &quot;ToggleButtonGadget functions&quot; &quot;XmToggleButtonGadgetGet\%State&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/ToggleBG.h&gt;
Boolean XmToggleButtonGadgetGetState(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmToggleButtonGadgetGetState</b> obtains the state of a ToggleButtonGadget.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ToggleButtonGadget ID</dd>
</dl>
<p>For a complete definition of ToggleButtonGadget and its associated resources, see <b><a href="/docs/linux/man/3-xmtogglebuttongadget/">XmToggleButtonGadget</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns True if the button is selected and False if the button is unselected.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtogglebuttongadget/">XmToggleButtonGadget</a></b>(3).</p>
