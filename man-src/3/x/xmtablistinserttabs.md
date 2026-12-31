---
title: "xmtablistinserttabs(3)"
name: "xmtablistinserttabs"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtablistinserttabs/"
description: "XmTabListInsertTabs – A convenience function that inserts tabs into a tab list \"XmTabListInsertTabs\""
---

<p><b>XmTabListInsertTabs</b> – A convenience function that inserts tabs into a tab list &quot;XmTabListInsertTabs&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmTabList XmTabListInsertTabs(
XmTabList oldlist,
XmTab *tabs,
Cardinal tab_count,
int position);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTabListInsertTabs</b> creates a new tab list that includes the tabs in <i>oldlist</i>. This function copies specified tabs to the tab list at the given position. The first <i>tab_count</i> tabs of the <i>tabs</i> array are added to the tab list. If <i>oldlist</i> is NULL, <b>XmTabListInsertTabs</b> creates a new tab list containing only the tabs specified.</p>
<dl> 
<dt><i>oldlist</i></dt> 
<dd>Specifies the tab list to add the tabs to. The function deallocates <i>oldlist</i> after extracting the required information.</dd> 
<dt><i>tabs</i></dt> 
<dd>Specifies a pointer to the tabs to be added to the tab list. It is the caller's responsibility to free the tabs in <i>tabs</i> by using <b>XmTabFree</b>.</dd> 
<dt><i>tab_count</i></dt> 
<dd>Specifies the number of tabs in <i>tabs</i>.</dd> 
<dt><i>position</i></dt> 
<dd>Specifies the position of the first new tab in the tab list. A value of 0 (zero) makes the first new tab the first tab in the tab list, a value of 1 makes it the second tab, and so on. If <i>position</i> is greater than the number of tabs in <i>oldlist</i>, then the tabs will be inserted at the end. If <i>position</i> is negative, the count will be backwards from the end. A value of -1 makes the first new tab the last tab, and so on.</dd>
</dl> <h2>RETURN</h2>
<p>If <i>tabs</i> is NULL or <i>tab_count</i> is 0 (zero), this function returns <i>oldlist</i>. Otherwise, it returns a new tab list. The function allocates space to hold the returned tab list. The application is responsible for managing the allocated space. The application can recover the allocated space by calling <b>XmTabListFree</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtablist/">XmTabList</a></b>(3) and <b><a href="/docs/linux/man/3-xmtablistfree/">XmTabListFree</a></b>(3).</p>
