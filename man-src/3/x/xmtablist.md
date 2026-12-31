---
title: "xmtablist(3)"
name: "xmtablist"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtablist/"
description: "XmTabList – Data type for a tab list \"XmTabList\""
---

<p><b>XmTabList</b> – Data type for a tab list &quot;XmTabList&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmTabList</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTabList</b> is the data type for a tab list. A tab list consists of tab stop list entries (<b>XmTab</b>s). Whenever a tab component is encountered while an <b>XmString</b> is being rendered, the origin of the next X draw depends on the next <b>XmTab</b>. If a tab stop would cause text to overlap, the x position for the segment is reset to follow immediately after the end of the previous segment.</p>
<p>Tab lists are specified in resource files with the following syntax:</p>

<pre><i>resource_spec</i><b>:</b> <i>tab</i> WHITESPACE [, WHITESPACE <i>tab</i> ]*</pre>
<p>The resource value string consists of one or more tabs separated by commas. Each <i>tab</i> identifies the value of the tab, the unit type, and whether the offset is relative or absolute. For example:</p>

<pre><i>tab</i> := <i>float</i> [ WHITESPACE <i>units</i> ]
<i>float</i> := [ <i>sign</i> ] [[ DIGIT]*. ]DIGIT+
<i>sign</i> := +</pre>
<p>where the presence or absence of <i>sign</i> indicates, respectively, a relative offset or an absolute offset. Note that negative tab values are not allowed. <i>units</i> indicates the unitType to use as described in the <b>XmConvertUnits</b> reference page.</p>
<p>For example, the following specifies a tab list consisting of a one inch absolute tab followed by a one inch relative tab:</p>

<pre>*tabList: 1in, +1in</pre>
<p>For resources of type, dimension, or position, you can specify units as described in the <b>XmNunitType</b> resource of the <b>XmGadget</b>, <b>XmManager</b>, or <b>XmPrimitive</b> reference page.</p> <h2>RELATED</h2>
<p>Refer to the <i>Motif Programmer's Guide</i> for more information about tabs and tab lists. <b><a href="/docs/linux/man/3-xmtablistcopy/">XmTabListCopy</a></b>(3), <b><a href="/docs/linux/man/3-xmtablistfree/">XmTabListFree</a></b>(3), <b><a href="/docs/linux/man/3-xmtablistgettab/">XmTabListGetTab</a></b>(3), <b><a href="/docs/linux/man/3-xmtablistinserttabs/">XmTabListInsertTabs</a></b>(3), <b><a href="/docs/linux/man/3-xmtablistremovetabs/">XmTabListRemoveTabs</a></b>(3), <b><a href="/docs/linux/man/3-xmtablistreplacepositions/">XmTabListReplacePositions</a></b>(3), and <b><a href="/docs/linux/man/3-xmtablisttabcount/">XmTabListTabCount</a></b>(3).</p>
