---
title: "xmtabstackselecttab(3)"
name: "xmtabstackselecttab"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtabstackselecttab/"
description: "XmTabStackSelectTab – A TabStack function that sets the currently displayed child \"XmTabStackSelecttab\" \"TabStack functions\" \"XmTabStackSelectTab\""
---

<p><b>XmTabStackSelectTab</b> – A TabStack function that sets the currently displayed child &quot;XmTabStackSelecttab&quot; &quot;TabStack functions&quot; &quot;XmTabStackSelectTab&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/TabStack.h&gt;
void    XmTabStackSelectTab(
Widget  widget,
Boolean notify);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTabStackSelectTab</b> sets the currently displayed child of the TabStack.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the TabStack widget ID</dd> 
<dt><i>notify</i></dt> 
<dd>Specifies weather to call XmNtabSelectedCallback as usual in response to the change of state</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtabstack/">XmTabStack</a></b>(3).</p>
