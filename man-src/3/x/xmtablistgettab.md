---
title: "xmtablistgettab(3)"
name: "xmtablistgettab"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtablistgettab/"
description: "XmTabListGetTab – A convenience function that returns a copy of a tab \"XmTabListGetTab\""
---

<p><b>XmTabListGetTab</b> – A convenience function that returns a copy of a tab &quot;XmTabListGetTab&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmTab XmTabListGetTab(
XmTabList tablist,
Cardinal position);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTabListGetTab</b> returns a copy of the tab that is located at the specified position in the tab list.</p>
<dl> 
<dt><i>tablist</i></dt> 
<dd>Specifies the tab list.</dd> 
<dt><i>position</i></dt> 
<dd>Specifies the position of the tab to be returned. A value of 0 (zero) returns the first tab in the tab list, a value of 1 returns the second tab, and so on.</dd>
</dl> <h2>RETURN</h2>
<p>Returns a copy of the tab that is located at the specified position in the tab list. If <i>position</i> is greater than or equal to the number of tabs in the tab list, this function returns NULL. The application is responsible for managing the space allocted by the returned tab copy. The application can recover this allocated space by calling <b>XmTabFree</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtabfree/">XmTabFree</a></b>(3) and <b><a href="/docs/linux/man/3-xmtablist/">XmTabList</a></b>(3).</p>
