---
title: "xmdropsitestartupdate(3)"
name: "xmdropsitestartupdate"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdropsitestartupdate/"
description: "XmDropSiteStartUpdate – A Drag and Drop function that facilitates processing updates to multiple drop sites \"XmDropSiteStartUpdate\" \"Drag and Drop functions\" \"XmDropSiteStartUpdate\""
---

<p><b>XmDropSiteStartUpdate</b> – A Drag and Drop function that facilitates processing updates to multiple drop sites &quot;XmDropSiteStartUpdate&quot; &quot;Drag and Drop functions&quot; &quot;XmDropSiteStartUpdate&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DragDrop.h&gt;
void XmDropSiteStartUpdate(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDropSiteStartUpdate</b> is used in conjunction with <b>XmDropSiteEndUpdate</b> to process updates to multiple drop sites within the same shell widget. <b>XmDropSiteStartUpdate</b> and <b>XmDropSiteEndUpdate</b> signal the beginning and the end respectively of a series of calls to <b>XmDropSiteUpdate</b>. Calls to <b>XmDropSiteStartUpdate</b> and <b>XmDropSiteEndUpdate</b> can be recursively stacked. Using these routines optimizes the processing of update information.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of any widget within a given hierarchy. The function uses this widget to identify the shell that contains the drop sites.</dd>
</dl>
<p>For a complete definition of DropSite and its associated resources, see <b><a href="/docs/linux/man/3-xmdropsite/">XmDropSite</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdropsite/">XmDropSite</a></b>(3), <b><a href="/docs/linux/man/3-xmdropsiteendupdate/">XmDropSiteEndUpdate</a></b>(3), and <b><a href="/docs/linux/man/3-xmdropsiteupdate/">XmDropSiteUpdate</a></b>(3).</p>
