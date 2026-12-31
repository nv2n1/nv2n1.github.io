---
title: "xmdroptransferadd(3)"
name: "xmdroptransferadd"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdroptransferadd/"
description: "XmDropTransferAdd – A Drag and Drop function that enables additional drop transfer entries to be processed after initiating a drop transfer \"XmDropTransferAdd\" \"Drag and Drop functions\" \"XmDropTransferAdd\""
---

<p><b>XmDropTransferAdd</b> – A Drag and Drop function that enables additional drop transfer entries to be processed after initiating a drop transfer &quot;XmDropTransferAdd&quot; &quot;Drag and Drop functions&quot; &quot;XmDropTransferAdd&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DragDrop.h&gt;
void XmDropTransferAdd(
Widget drop_transfer,
XmDropTransferEntryRec *transfers,
Cardinal num_transfers);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDropTransferAdd</b> identifies a list of additional drop transfer entries to be processed after a drop transfer is started.</p>
<dl> 
<dt><i>drop_transfer</i></dt> 
<dd>Specifies the ID of the DropTransfer widget returned by <b>XmDropTransferStart</b></dd> 
<dt><i>transfers</i></dt> 
<dd>Specifies the additional drop transfer entries that the receiver wants processed</dd> 
<dt><i>num_transfers</i></dt> 
<dd>Specifies the number of items in the <i>transfers</i> array</dd>
</dl>
<p>For a complete definition of DropTransfer and its associated resources, see <b><a href="/docs/linux/man/3-xmdroptransfer/">XmDropTransfer</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdragcontext/">XmDragContext</a></b>(3), <b><a href="/docs/linux/man/3-xmdroptransfer/">XmDropTransfer</a></b>(3), and <b><a href="/docs/linux/man/3-xmdroptransferstart/">XmDropTransferStart</a></b>(3).</p>
