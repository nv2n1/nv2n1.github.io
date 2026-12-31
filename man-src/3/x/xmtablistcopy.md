---
title: "xmtablistcopy(3)"
name: "xmtablistcopy"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtablistcopy/"
description: "XmTabListCopy – A convenience function that creates a new tab list from an existing list \"XmTabListCopy\""
---

<p><b>XmTabListCopy</b> – A convenience function that creates a new tab list from an existing list &quot;XmTabListCopy&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmTabList XmTabListCopy(
XmTabList tablist,
int offset,
Cardinal count);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTabListCopy</b> creates a new tab list consisting of a copy of a portion of the contents of the <i>tablist</i> argument. This function starts copying at the specified offset value of the tab list and copies <i>count</i> values.</p>
<dl> 
<dt><i>tablist</i></dt> 
<dd>Specifies a tab list to be copied.</dd> 
<dt><i>offset</i></dt> 
<dd>Specifies where to start copying. A value of 0 (zero) indicates begin at the beginning, a value of 1 indicates to skip the first tab, and so on. A negative indicates to begin counting backwards from the end. A value of -1 indicates to start copying from the last tab.</dd> 
<dt><i>count</i></dt> 
<dd>Specifies the number of tabs to copy. A value of 0 (zero) indicates to copy all elements from the starting point to the end (beginning if <i>offset</i> is negative) of the tab list.</dd>
</dl> <h2>RETURN</h2>
<p>If <i>tablist</i> is NULL, this function returns NULL. Otherwise, this function returns a newly allocated <b>XmTabList</b>. If the function does allocate an <b>XmTabList</b>, then the application is responsible for managing the allocated space. The application can recover the allocated space by calling <b>XmTabListFree</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtablist/">XmTabList</a></b>(3) and <b><a href="/docs/linux/man/3-xmtablistfree/">XmTabListFree</a></b>(3).</p>
