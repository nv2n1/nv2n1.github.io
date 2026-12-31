---
title: "xmtransferstartrequest(3)"
name: "xmtransferstartrequest"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtransferstartrequest/"
description: "XmTransferStartRequest – A toolkit function that begins a MULTIPLE transfer \"XmTransferStartRequest\" \"toolkit functions\" \"XmTransferStartRequest\""
---

<p><b>XmTransferStartRequest</b> – A toolkit function that begins a MULTIPLE transfer &quot;XmTransferStartRequest&quot; &quot;toolkit functions&quot; &quot;XmTransferStartRequest&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Transfer.h&gt;
void XmTransferStartRequest(
XtPointer transfer_id);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTransferStartRequest</b> begins a <b>MULTIPLE</b> request. The <b>MULTIPLE</b> request may contain one or more calls to <b>XmTransferValue</b>. Your application concludes a <b>MULTIPLE</b> request by calling <b>XmTransferSendRequest</b>.</p>
<p><b>XmTransferStartRequest</b> is typically called by a destination callback or by a transfer procedure.</p>
<dl> 
<dt><b>transfer_id</b></dt> 
<dd>Specifies a unique indentifier for the data transfer operation. You should use the <b>transfer_id</b> passed in the <b>XmDestinationCallbackStruct</b> or <b>XmSelectionCallbackStruct</b>.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtransfersetparameters/">XmTransferSetParameters</a></b>(3), <b><a href="/docs/linux/man/3-xmtransfersendrequest/">XmTransferSendRequest</a></b>(3), and <b><a href="/docs/linux/man/3-xmtransfervalue/">XmTransferValue</a></b>(3).</p>
