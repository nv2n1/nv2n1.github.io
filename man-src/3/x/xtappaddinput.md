---
title: "xtappaddinput(3)"
name: "xtappaddinput"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtappaddinput/"
description: "XtAppAddInput, XtRemoveInput – register and remove an input source"
---

<p>XtAppAddInput, XtRemoveInput – register and remove an input source</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>XtInputId XtAppAddInput(XtAppContext <i>app_context</i>, int <i>source</i>, XtPointer <i>condition</i>, XtInputCallbackProc <i>proc</i>, XtPointer <i>client_data</i>);</p>
<p>void XtRemoveInput(XtInputId <i>id</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>app_context</i></dt> 
<dd>Specifies the application context that identifies the application.</dd> 
<dt><i>client_data</i></dt> 
<dd>Specifies the argument that is to be passed to the specified procedure when input is available.</dd> 
<dt><i>condition</i></dt> 
<dd>Specifies the mask that indicates a read, write, or exception condition or some operating system dependent condition.</dd> 
<dt><i>id</i></dt> 
<dd>Specifies the ID returned from the corresponding <b>XtAppAddInput</b> call.</dd> 
<dt><i>proc</i></dt> 
<dd>Specifies the procedure that is to be called when input is available.</dd> 
<dt><i>source</i></dt> 
<dd>Specifies the source file descriptor on a UNIX-based system or other operating system dependent device specification.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtAppAddInput</b> function registers with the Intrinsics read routine a new source of events, which is usually file input but can also be file output. Note that file should be loosely interpreted to mean any sink or source of data. <b>XtAppAddInput</b> also specifies the conditions under which the source can generate events. When input is pending on this source, the callback procedure is called.</p>
<p>The legal values for the condition argument are operating-system dependent. On a UNIX-based system, the condition is some union of <b>XtInputReadMask</b>, <b>XtInputWriteMask</b>, and <b>XtInputExceptMask</b>. The <b>XtRemoveInput</b> function causes the Intrinsics read routine to stop watching for input from the input source.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtappaddtimeout/">XtAppAddTimeOut</a>(3),<a href="/docs/linux/man/3-xtappaddsignal/">XtAppAddSignal</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p> <h2>BUGS</h2>
<p>In ANSI C it is necessary to cast the condition to an XtPointer, e.g.:</p>
<p>XtAppAddInput(app_context,</p><p><br/>
source,
<br/>
<b>(XtPointer)</b> (XtInputReadMask | XtInputWriteMask),
<br/>
proc,
<br/>
client_data);</p>
