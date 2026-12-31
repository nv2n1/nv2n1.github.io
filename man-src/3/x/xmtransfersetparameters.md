---
title: "xmtransfersetparameters(3)"
name: "xmtransfersetparameters"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtransfersetparameters/"
description: "XmTransferSetParameters – A toolkit function that establishes parameters to be passed by the next call to XmTransferValue \"XmTransferSetParameters\" \"toolkit functions\" \"XmTransferSetParameters\""
---

<p><b>XmTransferSetParameters</b> – A toolkit function that establishes parameters to be passed by the next call to XmTransferValue &quot;XmTransferSetParameters&quot; &quot;toolkit functions&quot; &quot;XmTransferSetParameters&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Transfer.h&gt;
void XmTransferSetParameters(
XtPointer transfer_id,
XtPointer parm,
int parm_fmt,
unsigned long parm_length,
Atom parm_type);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTransferSetParameters</b> establishes a parameter definition. Your application calls <b>XmTransferSetParameters</b> just before calling <b>XmTransferValue</b>, and only if <b>XmTransferValue</b> needs to transfer a value containing a parameter.</p>
<dl> 
<dt><b>transfer_id</b></dt> 
<dd>Specifies a unique indentifier for the data transfer operation. The value must be the same as the value of the <b>transfer_id</b> member of the <b>XmDestinationCallbackStruct</b> passed to the <b>XmNdestinationCallback</b> procedure.</dd> 
<dt><i>parm</i></dt> 
<dd>Specifies parameters to be passed to the conversion routine (and the <b>XmNconvertCallback</b> procedures, if any) of the widget that owns the selection. The type and length of parameters are target-specific. If the target takes no parameters, the value is NULL.</dd> 
<dt><i>parm_fmt</i></dt> 
<dd>Specifies whether the data in <i>parm</i> should be viewed as a list of 8-bit, 16-bit, or 32-bit quantities. Possible values are 0 (when <i>parm</i> is NULL), 8, 16, and 32.</dd> 
<dt><i>parm_length</i></dt> 
<dd>Specifies the number of elements of data in <i>parm</i>, where each element has the number of bits specified by <i>parm_fmt</i>. When <i>parm</i> is NULL, the value is 0.</dd> 
<dt><i>parm_type</i></dt> 
<dd>Specifies the type of <i>parm</i>.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtransfersendrequest/">XmTransferSendRequest</a></b>(3), <b><a href="/docs/linux/man/3-xmtransferstartrequest/">XmTransferStartRequest</a></b>(3), and <b><a href="/docs/linux/man/3-xmtransfervalue/">XmTransferValue</a></b>(3).</p>
