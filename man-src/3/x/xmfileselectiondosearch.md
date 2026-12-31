---
title: "xmfileselectiondosearch(3)"
name: "xmfileselectiondosearch"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmfileselectiondosearch/"
description: "XmFileSelectionDoSearch – A FileSelectionBox function that initiates a directory search \"XmFileSelectionDoSearch\" \"FileSelectionBox functions\" \"XmFileSelectionDoSearch\""
---

<p><b>XmFileSelectionDoSearch</b> – A FileSelectionBox function that initiates a directory search &quot;XmFileSelectionDoSearch&quot; &quot;FileSelectionBox functions&quot; &quot;XmFileSelectionDoSearch&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/FileSB.h&gt;
void XmFileSelectionDoSearch(
Widget widget,
XmString dirmask);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmFileSelectionDoSearch</b> initiates a directory and file search in a FileSelectionBox widget. For a description of the actions that the FileSelectionBox takes when doing a search, see <b><a href="/docs/linux/man/3-xmfileselectionbox/">XmFileSelectionBox</a></b>(3).</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the FileSelectionBox widget ID.</dd> 
<dt><i>dirmask</i></dt> 
<dd>Specifies the directory mask used in determining the directories and files displayed in the FileSelectionBox lists. This value is used as the <i>mask</i> member of the input data <b>XmFileSelectionBoxCallbackStruct</b> structure passed to the FileSelectionBox's <b>XmNqualifySearchDataProc</b>. The <i>dir</i> and <i>pattern</i> members of that structure are NULL.</dd>
</dl>
<p>For a complete definition of FileSelectionBox and its associated resources, see <b><a href="/docs/linux/man/3-xmfileselectionbox/">XmFileSelectionBox</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmfileselectionbox/">XmFileSelectionBox</a></b>(3).</p>
