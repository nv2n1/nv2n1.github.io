---
title: "xmtransfervalue(3)"
name: "xmtransfervalue"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtransfervalue/"
description: "XmTransferValue – A toolkit function that transfers data to a destination \"XmTransferValue\" \"toolkit functions\" \"XmTransferValue\""
---

<p><b>XmTransferValue</b> – A toolkit function that transfers data to a destination &quot;XmTransferValue&quot; &quot;toolkit functions&quot; &quot;XmTransferValue&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
void XmTransferValue(
XtPointer transfer_id,
Atom target,
XtCallbackProc proc,
XtPointer client_data,
Time time);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmTransferValue</b> converts a selection, transferring any data from the selection owner, in the context of an already-initiated data transfer operation. An application can call this routine from an <b>XmNdestinationCallback</b> procedure or any function called as a result.</p>
<p>The caller of <b>XmTransferValue</b> supplies the target to which the selection is converted. The caller also supplies a callback procedure to handle the data that results from the conversion.</p>
<dl> 
<dt><b>transfer_id</b></dt> 
<dd>Specifies a unique indentifier for the data transfer operation. The value must be the same as the value of the <b>transfer_id</b> member of the <b>XmDestinationCallbackStruct</b> passed to the <b>XmNdestinationCallback</b> procedure.</dd> 
<dt><i>target</i></dt> 
<dd>Specifies the target to which the selection is to be converted.</dd> 
<dt><i>proc</i></dt> 
<dd>Specifies a callback procedure to be invoked when the selection has been converted and the data, if any, is available. This procedure is responsible for inserting or otherwise handling any data transferred. The procedure can also terminate the data transfer by calling <b>XmTransferDone</b>. The <i>proc</i> receives three arguments:</dd>
</dl> <dl> 
<dt> •</dt> 
<dd>The widget that requested the conversion</dd> 
<dt> •</dt> 
<dd>The value of the <i>client_data</i> argument</dd> 
<dt> •</dt> 
<dd>A pointer to an <b>XmSelectionCallbackStruct</b></dd>
</dl> <dl> 
 
<dd>This procedure can be called before or after <b>XmTransferValue</b> returns.</dd> 
<dt><i>client_data</i></dt> 
<dd>Specifies data to be passed to the callback procedure (the value of the <i>proc</i> argument) when the selection has been converted.</dd> 
<dt><i>time</i></dt> 
<dd>Specifies the time of the <b>XEvent</b> that triggered the data transfer. You should typically set this field to <b>XtLastTimestampProcessed</b>.</dd>
</dl>
<p>The callback procedure (the value of the <i>proc</i> argument) receives a pointer to an <b>XmSelectionCallbackStruct</b>, which has the following definition:</p>

<pre>typedef struct
{
        int <i>reason</i>;
        XEvent *<i>event</i>;
        Atom <i>selection</i>;
        Atom <i>target</i>;
        Atom <i>type</i>;
        XtPointer <i>transfer_id</i>;
        int <i>flags</i>;
        int <i>remaining</i>;
        XtPointer <i>value</i>;
        unsigned long <i>length</i>;
        int <i>format</i>;
} XmSelectionCallbackStruct;</pre>
<dl> 
<dt><i>reason</i></dt> 
<dd>Indicates why the callback was invoked.</dd> 
<dt><i>event</i></dt> 
<dd>Points to the <b>XEvent</b> that triggered the callback. It can be NULL.</dd> 
<dt><i>selection</i></dt> 
<dd>Specifies the selection that has been converted.</dd> 
<dt><i>target</i></dt> 
<dd>Specifies the target to which <b>XmTransferValue</b> requested conversion. The value is the same as the value of the <i>target</i> argument to <b>XmTransferValue</b>.</dd> 
<dt><i>type</i></dt> 
<dd>Specifies the type of the selection value. This is not the target, but the type used to represent the target. The value <b>XT_CONVERT_FAIL</b> means that the selection owner did not respond to the conversion request within the Intrinsics selection timeout interval.</dd> 
<dt><b>transfer_id</b></dt> 
<dd>Specifies a unique indentifier for the data transfer operation. The value is the same as the value of the <b>transfer_id</b> argument to <b>XmTransferValue</b>.</dd> 
<dt><i>flags</i></dt> 
<dd>This member is currently unused. The value is always <b>XmSELECTION_DEFAULT</b>.</dd> 
<dt><i>remaining</i></dt> 
<dd>Indicates the number of transfers remaining for the operation specified by <b>transfer_id</b>.</dd> 
<dt><i>value</i></dt> 
<dd>Represents the data transferred by this request. The application is responsible for freeing the value by calling <b>XtFree</b>.</dd> 
<dt><i>length</i></dt> 
<dd>Indicates the number of elements of data in <i>value</i>, where each element has the size symbolized by <i>format</i>. If <i>value</i> is NULL, <i>length</i> is 0.</dd> 
<dt><i>format</i></dt> 
<dd>Indicates whether the data in <i>value</i> should be viewed as a list of <i>char</i>, <i>short</i>, or <i>long</i> quantities. Possible values are 8 (for a list of <i>char</i>), 16 (for a list of <i>short</i>), or 32 (for a list of <i>long</i>).</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtransfersetparameters/">XmTransferSetParameters</a></b>(3), <b><a href="/docs/linux/man/3-xmtransfersendrequest/">XmTransferSendRequest</a></b>(3), and <b><a href="/docs/linux/man/3-xmtransferstartrequest/">XmTransferStartRequest</a></b>(3).</p>
