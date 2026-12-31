---
title: "xmtablistfree(3)"
name: "xmtablistfree"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtablistfree/"
description: "XmTabListFree – A convenience function that frees the memory of a new tab list \"XmTabListFree\""
---

<p><b>XmTabListFree</b> – A convenience function that frees the memory of a new tab list &quot;XmTabListFree&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
void XmTabListFree(
XmTabList tablist);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTabListFree</b> recovers memory used by a tab list. In addition, this function frees all contained tabs. If the <i>tablist</i> is NULL, the function returns immediately.</p>
<dl> 
<dt><i>tablist</i></dt> 
<dd>Specifies the tab list to be freed.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtablist/">XmTabList</a></b>(3).</p>
