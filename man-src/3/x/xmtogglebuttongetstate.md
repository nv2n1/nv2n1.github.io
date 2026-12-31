---
title: "xmtogglebuttongetstate(3)"
name: "xmtogglebuttongetstate"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtogglebuttongetstate/"
description: "XmToggleButtonGetState – A ToggleButton function that obtains the state of a ToggleButton \"XmToggleButtonGetState\" \"ToggleButton functions\" \"XmToggleButtonGetState\""
---

<p><b>XmToggleButtonGetState</b> – A ToggleButton function that obtains the state of a ToggleButton &quot;XmToggleButtonGetState&quot; &quot;ToggleButton functions&quot; &quot;XmToggleButtonGetState&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/ToggleB.h&gt;
Boolean XmToggleButtonGetState(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmToggleButtonGetState</b> obtains the state of a ToggleButton.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ToggleButton widget ID</dd>
</dl>
<p>For a complete definition of ToggleButton and its associated resources, see <b><a href="/docs/linux/man/3-xmtogglebutton/">XmToggleButton</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns True if the button is selected and False if the button is unselected.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtogglebutton/">XmToggleButton</a></b>(3).</p>
