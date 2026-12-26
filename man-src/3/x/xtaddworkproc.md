---
title: "xtaddworkproc(3)"
name: "xtaddworkproc"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtaddworkproc/"
description: "XtAddInput, XtAddTimeOut, XtAddWorkProc – register input, timeout, and workprocs"
---

<p>XtAddInput, XtAddTimeOut, XtAddWorkProc – register input, timeout, and workprocs</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>XtInputId XtAddInput(int <i>source</i>, XtPointer <i>condition</i>, XtInputCallbackProc <i>proc</i>, XtPointer <i>client_data</i>);</p>
<p>XtIntervalId XtAddTimeOut(unsigned long <i>interval</i>, XtTimerCallbackProc <i>proc</i>, XtPointer <i>client_data</i>);</p>
<p>XtWorkProcId XtAddWorkProc(XtWorkProc <i>proc</i>, XtPointer <i>client_data</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>client_data</i></dt> 
<dd>Specifies the argument that is to be passed to the specified procedure when input is available</dd> 
<dt><i>condition</i></dt> 
<dd>Specifies the mask that indicates a read, write, or exception condition or some operating system dependent condition.</dd> 
<dt><i>proc</i></dt> 
<dd>Specifies the procedure that is to be called when input is available.</dd> 
<dt><i>source</i></dt> 
<dd>Specifies the source file descriptor on a UNIX-based system or other operating system dependent device specification.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>XtAddInput</b> has been replaced by <b>XtAppAddInput.</b></p>
<p><b>XtAddTimeOut</b> has been replaced by <b>XtAppAddTimeOut.</b></p>
<p><b>XtAddWorkProc</b> has been replaced by <b>XtAppAddWorkProc</b>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtappaddinput/">XtAppAddInput</a>(3), <a href="/docs/linux/man/3-xtappaddtimeout/">XtAppAddTimeOut</a>(3), <a href="/docs/linux/man/3-xtappaddworkproc/">XtAppAddWorkProc</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
