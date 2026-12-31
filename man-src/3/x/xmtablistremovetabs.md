---
title: "xmtablistremovetabs(3)"
name: "xmtablistremovetabs"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtablistremovetabs/"
description: "XmTabListRemoveTabs – A convenience function that removes noncontiguous tabs \"XmTabListRemoveTabs\""
---

<p><b>XmTabListRemoveTabs</b> – A convenience function that removes noncontiguous tabs &quot;XmTabListRemoveTabs&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmTabList XmTabListRemoveTabs(
XmTabList oldlist,
Cardinal *position_list,
Cardinal position_count);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTabListRemoveTabs</b> removes noncontiguous tabs from a tab list. The function creates a new tab list by copying the contents of <i>oldlist</i> and removing all tabs whose corresponding positions appear in the <i>position_list</i> array. A warning message is displayed if a specified position is invalid; for example, if the value is a number greater than the number of tabs in the tab list.</p>
<dl> 
<dt><i>tablist</i></dt> 
<dd>Specifies the tab list. The function deallocates <i>oldlist</i> and the tabs it contains after extracting the required information.</dd> 
<dt><i>position_list</i></dt> 
<dd>Specifies an array of the tab positions to be removed. The position of the first tab in the list is 0 (zero), the position of the second tab is 1, and so on.</dd> 
<dt><i>position_count</i></dt> 
<dd>Specifies the number of elements in the <i>position_list</i>.</dd>
</dl> <h2>RETURN</h2>
<p>If <i>oldlist</i> or <i>position_list</i> is NULL, or <i>position_count</i> is 0 (zero), returns <i>oldlist</i>. Otherwise, this function returns the new tab list. The function allocates space to hold the returned tab list. The application is responsible for managing the allocated space. The application can recover the allocated space by calling <b>XmTabListFree</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtablist/">XmTabList</a></b>(3) and <b><a href="/docs/linux/man/3-xmtablistfree/">XmTabListFree</a></b>(3).</p>
