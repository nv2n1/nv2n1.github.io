---
title: "xmdroptransferstart(3)"
name: "xmdroptransferstart"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdroptransferstart/"
description: "XmDropTransferStart – A Drag and Drop function that initiates a drop transfer \"XmDropTransferStart\" \"Drag and Drop functions\" \"XmDropTransferStart\""
---

<p><b>XmDropTransferStart</b> – A Drag and Drop function that initiates a drop transfer &quot;XmDropTransferStart&quot; &quot;Drag and Drop functions&quot; &quot;XmDropTransferStart&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DragDrop.h&gt;
Widget XmDropTransferStart(
Widget widget,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDropTransferStart</b> initiates a drop transfer and uses the specified argument list to initialize an <b>XmDropTransfer</b> object. The DropTransfer object can be manipulated with <b>XtSetValues</b> and <b>XtGetValues</b> until the last call to the <b>XmNtransferProc</b> procedure is made. After that point, the result of using the widget pointer is undefined. The DropTransfer object is freed by the toolkit when a transfer is complete.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the DragContext widget associated with the transaction</dd> 
<dt><i>arglist</i></dt> 
<dd>Specifies the argument list</dd> 
<dt><i>argcount</i></dt> 
<dd>Specifies the number of attribute/value pairs in the argument list (<i>arglist</i>)</dd>
</dl>
<p>For a complete definition of DropTransfer and its associated resources, see <b><a href="/docs/linux/man/3-xmdroptransfer/">XmDropTransfer</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the ID of the DropTransfer widget.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdragcontext/">XmDragContext</a></b>(3), <b><a href="/docs/linux/man/3-xmdroptransfer/">XmDropTransfer</a></b>(3), and <b><a href="/docs/linux/man/3-xmdroptransferadd/">XmDropTransferAdd</a></b>(3).</p>
