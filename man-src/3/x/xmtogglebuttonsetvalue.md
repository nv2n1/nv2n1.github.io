---
title: "xmtogglebuttonsetvalue(3)"
name: "xmtogglebuttonsetvalue"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtogglebuttonsetvalue/"
description: "XmToggleButtonSetValue – A ToggleButton function that sets or changes the current state \"XmToggleButtonSetValue\" \"ToggleButton functions\" \"XmToggleButtonSetValue\""
---

<p><b>XmToggleButtonSetValue</b> – A ToggleButton function that sets or changes the current state &quot;XmToggleButtonSetValue&quot; &quot;ToggleButton functions&quot; &quot;XmToggleButtonSetValue&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/ToggleB.h&gt;
void XmToggleButtonSetValue(
Widget widget,
XmToggleButtonState state,
Boolean notify);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmToggleButtonSetValue</b> sets or changes the ToggleButton's current state.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ToggleButton widget ID.</dd> 
<dt><i>state</i></dt> 
<dd>Specifies whether the ToggleButton state is selected or unselected. If the value is True, the button state is selected; if it is False, the button state is unselected, if it is <b>XmINDETERMINATE</b>, the button state is neither.</dd> 
<dt><i>notify</i></dt> 
<dd>Indicates whether <b>XmNvalueChangedCallback</b> is called; it can be either True or False. The <b>XmNvalueChangedCallback</b> is only called when this function changes the state of the ToggleButton. When this argument is True and the ToggleButton is a child of a RowColumn widget whose <b>XmNradioBehavior</b> is True, setting the ToggleButton causes other ToggleButton and ToggleButtonGadget children of the RowColumn to be unselected.</dd>
</dl>
<p>For a complete definition of ToggleButton and its associated resources, see <b><a href="/docs/linux/man/3-xmtogglebutton/">XmToggleButton</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtogglebutton/">XmToggleButton</a></b>(3).</p>
