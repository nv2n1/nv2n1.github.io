---
title: "xmtransferdone(3)"
name: "xmtransferdone"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtransferdone/"
description: "XmTransferDone – A toolkit function that completes a data transfer \"XmTransferDone\" \"toolkit functions\" \"XmTransferDone\""
---

<p><b>XmTransferDone</b> – A toolkit function that completes a data transfer &quot;XmTransferDone&quot; &quot;toolkit functions&quot; &quot;XmTransferDone&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
void XmTransferDone(
XtPointer transfer_id,
XmTransferStatus status);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTransferDone</b> completes an already-initiated data transfer operation. An application can call this routine from an <b>XmNdestinationCallback</b> procedure or any function called as a result, including the selection procedures called as a result of calls to <b>XmTransferValue</b>.</p>
<p>The caller of <b>XmTransferDone</b> supplies an identifier for the transfer operation and an indication of the completion status. <b>XmTransferDone</b> causes any remaining transfers for the operation to be discarded.</p>
<dl> 
<dt><b>transfer_id</b></dt> 
<dd>Specifies a unique indentifier for the data transfer operation. The value must be the same as the value of the <b>transfer_id</b> member of the <b>XmDestinationCallbackStruct</b> passed to the <b>XmNdestinationCallback</b> procedure.</dd> 
<dt><i>status</i></dt> 
<dd>Specifies the completion status of the data transfer. Following are the possible values:</dd>
</dl> <dl> 
<dt><b>XmTRANSFER_DONE_SUCCEED</b></dt> 
<dd>The transfer was completed successfully. This status has the following additional effects:</dd>
</dl> <dl> 
<dt> •</dt> 
<dd>For a move operation, the selection owner receives a request to convert the selection to the <b>DELETE</b> target.</dd> 
<dt> •</dt> 
<dd>If a <b>TRANSACT</b> operation is in progress, the owner receives a request to commit the transaction.</dd> 
<dt> •</dt> 
<dd>If a <b>PERSIST</b> or <b>_MOTIF_SNAPSHOT</b> operation is in progress, the owner receives a notification that the operation is finished.</dd> 
<dt> •</dt> 
<dd>The widget class destination procedure is not called.</dd>
</dl> <dl> 
<dt><b>XmTRANSFER_DONE_FAIL</b></dt> 
<dd>The transfer was completed unsuccessfully. This status has the following additional effects:</dd>
</dl> <dl> 
<dt> •</dt> 
<dd>For a move operation, the selection owner does not receive a request to convert the selection to the <b>DELETE</b> target.</dd> 
<dt> •</dt> 
<dd>For a drag and drop operation, the DropTransfer's <b>XmNtransferStatus</b> is set to <b>XmTRANSFER_FAILURE</b>.</dd> 
<dt> •</dt> 
<dd>If a <b>TRANSACT</b> operation is in progress, the owner receives a request to abort the transaction.</dd> 
<dt> •</dt> 
<dd>If a <b>PERSIST</b> or <b>_MOTIF_SNAPSHOT</b> operation is in progress, the owner receives a notification that the operation is finished.</dd> 
<dt> •</dt> 
<dd>The widget class destination procedure is not called.</dd>
</dl> <dl> 
<dt><b>XmTRANSFER_DONE_CONTINUE</b></dt> 
<dd>This status has the same effect as <b>XmTRANSFER_DONE_SUCCEED</b>, except that if a <b>PERSIST</b> or <b>_MOTIF_SNAPSHOT</b> operation is in progress, the owner does not receive a notification that the operation is finished.</dd> 
<dt><b>XmTRANSFER_DONE_DEFAULT</b></dt> 
<dd>The widget class destination procedure is called. Further effects depend on the actions of that procedure.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtransfersendrequest/">XmTransferSendRequest</a></b>(3), <b><a href="/docs/linux/man/3-xmtransferstartrequest/">XmTransferStartRequest</a></b>(3), <b><a href="/docs/linux/man/3-xmtransferstartrequest/">XmTransferStartRequest</a></b>(3), and <b><a href="/docs/linux/man/3-xmtransfervalue/">XmTransferValue</a></b>(3).</p>
