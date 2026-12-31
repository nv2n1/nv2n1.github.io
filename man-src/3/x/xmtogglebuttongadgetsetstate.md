---
title: "xmtogglebuttongadgetsetstate(3)"
name: "xmtogglebuttongadgetsetstate"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtogglebuttongadgetsetstate/"
description: "XmToggleButtonGadgetSetState – A ToggleButtonGadget function that sets or changes the current state \"XmToggleButtonGadgetSet\\%State\" \"ToggleButtonGadget functions\" \"XmToggleButtonGadgetSet\\%State\""
---

<p><b>XmToggleButtonGadgetSetState</b> – A ToggleButtonGadget function that sets or changes the current state &quot;XmToggleButtonGadgetSet\%State&quot; &quot;ToggleButtonGadget functions&quot; &quot;XmToggleButtonGadgetSet\%State&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/ToggleBG.h&gt;
void XmToggleButtonGadgetSetState(
Widget widget,
Boolean state,
Boolean notify);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmToggleButtonGadgetSetState</b> sets or changes the ToggleButtonGadget's current state.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ToggleButtonGadget widget ID.</dd> 
<dt><i>state</i></dt> 
<dd>Specifies a Boolean value that indicates whether the ToggleButtonGadget state is selected or unselected. If the value is True, the button state is selected; if it is False, the button state is unselected.</dd> 
<dt><i>notify</i></dt> 
<dd>Indicates whether <b>XmNvalueChangedCallback</b> is called; it can be either True or False. The <b>XmNvalueChangedCallback</b> is only called when this function changes the state of the ToggleButtonGadget. When this argument is True and the ToggleButtonGadget is a child of a RowColumn widget whose <b>XmNradioBehavior</b> is True, setting the ToggleButtonGadget causes other ToggleButton and ToggleButtonGadget children of the RowColumn to be unselected.</dd>
</dl>
<p>For a complete definition of ToggleButtonGadget and its associated resources, see <b><a href="/docs/linux/man/3-xmtogglebuttongadget/">XmToggleButtonGadget</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtogglebuttongadget/">XmToggleButtonGadget</a></b>(3).</p>
