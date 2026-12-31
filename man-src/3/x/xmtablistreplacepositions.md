---
title: "xmtablistreplacepositions(3)"
name: "xmtablistreplacepositions"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtablistreplacepositions/"
description: "XmTabListReplacePositions – A convenience function that creates a new tab list with replacement tabs \"XmTabListReplacePositions\""
---

<p><b>XmTabListReplacePositions</b> – A convenience function that creates a new tab list with replacement tabs &quot;XmTabListReplacePositions&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmTabList XmTabListReplacePositions(
XmTabList oldlist,
Cardinal *position_list,
XmTab *tabs,
Cardinal tab_count);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTabListReplacePositions</b> creates a new tab list that contains the contents of <i>oldlist</i>, but with the tabs at the positions in <i>position_list</i> replaced with copies of the corresponding tabs in <i>tabs</i>. A warning message is displayed if a specified position is invalid; for example, if the value is a number greater than the number of tabs in the tab list.</p>
<p>This function deallocates the original tab list after extracting the required information. It is the caller's responsibility to free the tabs in <i>tabs</i> by using the <b>XmTabFree</b> function.</p>
<dl> 
<dt><i>oldlist</i></dt> 
<dd>Specifies the tab list. The function deallocates the tab list after extracting the required information.</dd> 
<dt><i>position_list</i></dt> 
<dd>Specifies an array of positions of the tabs to be replaced. The position of the first tab is 0 (zero), the position of the second tab is 1, and so on.</dd> 
<dt><i>tabs</i></dt> 
<dd>Specifies an array of the replacement tabs.</dd> 
<dt><i>tab_count</i></dt> 
<dd>Specifies the number of elements in <i>position_list</i> and <i>tabs</i>.</dd>
</dl> <h2>RETURN</h2>
<p>If <i>tabs</i>, <i>oldlist</i>, or <i>position_list</i> is NULL, or <i>tab_count</i> is 0 (zero), returns <i>oldlist</i>. Otherwise, this function returns the new tab list. The function allocates space to hold the returned tab list. The application is responsible for managing the allocated space. The application can recover the allocated space by calling <b>XmTabListFree</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtablist/">XmTabList</a></b>(3).</p>
