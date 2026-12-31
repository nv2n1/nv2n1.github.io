---
title: "xmtransfersendrequest(3)"
name: "xmtransfersendrequest"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtransfersendrequest/"
description: "XmTransferSendRequest – A toolkit function that transfers a MULTIPLE request \"XmTransferSendRequest\" \"toolkit functions\" \"XmTransferSendRequest\""
---

<p><b>XmTransferSendRequest</b> – A toolkit function that transfers a MULTIPLE request &quot;XmTransferSendRequest&quot; &quot;toolkit functions&quot; &quot;XmTransferSendRequest&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Transfer.h&gt;
void XmTransferSendRequest(
XtPointer transfer_id,
Time time);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTransferSendRequest</b> marks the end of a MULTIPLE request started by <b>XmTransferStartRequest</b>.</p>
<dl> 
<dt><b>transfer_id</b></dt> 
<dd>Specifies a unique indentifier for the data transfer operation.</dd> 
<dt><i>time</i></dt> 
<dd>Specifies the time of the <b>XEvent</b> that triggered the data transfer. You should typically set this field to <b>XtLastTimestampProcessed</b>.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtransfersetparameters/">XmTransferSetParameters</a></b>(3), <b><a href="/docs/linux/man/3-xmtransferstartrequest/">XmTransferStartRequest</a></b>(3), and <b><a href="/docs/linux/man/3-xmtransfervalue/">XmTransferValue</a></b>(3).</p>
