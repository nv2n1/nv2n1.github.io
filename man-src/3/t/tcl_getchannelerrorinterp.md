---
title: "tcl_getchannelerrorinterp(3)"
name: "tcl_getchannelerrorinterp"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_getchannelerrorinterp/"
description: "Tcl_SetChannelError, Tcl_SetChannelErrorInterp, Tcl_GetChannelError, Tcl_GetChannelErrorInterp – functions to create/intercept Tcl errors by channel drivers."
---

<p>Tcl_SetChannelError, Tcl_SetChannelErrorInterp, Tcl_GetChannelError, Tcl_GetChannelErrorInterp – functions to create/intercept Tcl errors by channel drivers.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
void
Tcl_SetChannelError(chan, msg)
void
Tcl_SetChannelErrorInterp(interp, msg)
void
Tcl_GetChannelError(chan, msgPtr)
void
Tcl_GetChannelErrorInterp(interp, msgPtr)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Channel <i>chan</i> (in)</dt> 
<dd>Refers to the Tcl channel whose bypass area is accessed.</dd> 
<dt>Tcl_Interp* <i>interp</i> (in)</dt> 
<dd>Refers to the Tcl interpreter whose bypass area is accessed.</dd> 
<dt>Tcl_Obj* <i>msg</i> (in)</dt> 
<dd>Error message put into a bypass area. A list of return options and values, followed by a string message. Both message and the option/value information are optional.</dd> 
<dt>Tcl_Obj** <i>msgPtr</i> (out)</dt> 
<dd>Reference to a place where the message stored in the accessed bypass area can be stored in.  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>The current definition of a Tcl channel driver does not permit the direct return of arbitrary error messages, except for the setting and retrieval of channel options. All other functions are restricted to POSIX error codes.</p>
<p>The functions described here overcome this limitation. Channel drivers are allowed to use <b>Tcl_SetChannelError</b> and <b>Tcl_SetChannelErrorInterp</b> to place arbitrary error messages in <b>bypass areas</b> defined for channels and interpreters. And the generic I/O layer uses <b>Tcl_GetChannelError</b> and <b>Tcl_GetChannelErrorInterp</b> to look for messages in the bypass areas and arrange for their return as errors. The POSIX error codes set by a driver are used now if and only if no messages are present.</p>
<p><b>Tcl_SetChannelError</b> stores error information in the bypass area of the specified channel. The number of references to the <b>msg</b> value goes up by one. Previously stored information will be discarded, by releasing the reference held by the channel. The channel reference must not be NULL.</p>
<p><b>Tcl_SetChannelErrorInterp</b> stores error information in the bypass area of the specified interpreter. The number of references to the <b>msg</b> value goes up by one. Previously stored information will be discarded, by releasing the reference held by the interpreter. The interpreter reference must not be NULL.</p>
<p><b>Tcl_GetChannelError</b> places either the error message held in the bypass area of the specified channel into <i>msgPtr</i>, or NULL; and resets the bypass, that is, after an invocation all following invocations will return NULL, until an intervening invocation of <b>Tcl_SetChannelError</b> with a non-NULL message. The <i>msgPtr</i> must not be NULL. The reference count of the message is not touched. The reference previously held by the channel is now held by the caller of the function and it is its responsibility to release that reference when it is done with the value.</p>
<p><b>Tcl_GetChannelErrorInterp</b> places either the error message held in the bypass area of the specified interpreter into <i>msgPtr</i>, or NULL; and resets the bypass, that is, after an invocation all following invocations will return NULL, until an intervening invocation of <b>Tcl_SetChannelErrorInterp</b> with a non-NULL message. The <i>msgPtr</i> must not be NULL. The reference count of the message is not touched. The reference previously held by the interpreter is now held by the caller of the function and it is its responsibility to release that reference when it is done with the value.</p>
<p>Which functions of a channel driver are allowed to use which bypass function is listed below, as is which functions of the public channel API may leave a messages in the bypass areas.</p>
<dl> 
<dt><b>Tcl_DriverCloseProc</b></dt> 
<dd>May use <b>Tcl_SetChannelErrorInterp</b>, and only this function.</dd> 
<dt><b>Tcl_DriverInputProc</b></dt> 
<dd>May use <b>Tcl_SetChannelError</b>, and only this function.</dd> 
<dt><b>Tcl_DriverOutputProc</b></dt> 
<dd>May use <b>Tcl_SetChannelError</b>, and only this function.</dd> 
<dt><b>Tcl_DriverSeekProc</b></dt> 
<dd>May use <b>Tcl_SetChannelError</b>, and only this function.</dd> 
<dt><b>Tcl_DriverWideSeekProc</b></dt> 
<dd>May use <b>Tcl_SetChannelError</b>, and only this function.</dd> 
<dt><b>Tcl_DriverSetOptionProc</b></dt> 
<dd>Has already the ability to pass arbitrary error messages. Must <i>not</i> use any of the new functions.</dd> 
<dt><b>Tcl_DriverGetOptionProc</b></dt> 
<dd>Has already the ability to pass arbitrary error messages. Must <i>not</i> use any of the new functions.</dd> 
<dt><b>Tcl_DriverWatchProc</b></dt> 
<dd>Must <i>not</i> use any of the new functions. Is internally called and has no ability to return any type of error whatsoever.</dd> 
<dt><b>Tcl_DriverBlockModeProc</b></dt> 
<dd>May use <b>Tcl_SetChannelError</b>, and only this function.</dd> 
<dt><b>Tcl_DriverGetHandleProc</b></dt> 
<dd>Must <i>not</i> use any of the new functions. It is only a low-level function, and not used by Tcl commands.</dd> 
<dt><b>Tcl_DriverHandlerProc</b></dt> 
<dd>Must <i>not</i> use any of the new functions. Is internally called and has no ability to return any type of error whatsoever.</dd>
</dl>
<p>Given the information above the following public functions of the Tcl C API are affected by these changes; when these functions are called, the channel may now contain a stored arbitrary error message requiring processing by the caller.</p> <pre><b>Tcl_Flush</b>	<b>Tcl_GetsObj</b>	<b>Tcl_Gets</b>
<b>Tcl_ReadChars</b>	<b>Tcl_ReadRaw</b>	<b>Tcl_Read</b>
<b>Tcl_Seek</b>	<b>Tcl_StackChannel</b>	<b>Tcl_Tell</b>
<b>Tcl_WriteChars</b>	<b>Tcl_WriteObj</b>	<b>Tcl_WriteRaw</b>
<b>Tcl_Write</b></pre> 
<p>All other API functions are unchanged. In particular, the functions below leave all their error information in the interpreter result.</p> <pre><b>Tcl_Close</b>	<b>Tcl_UnstackChannel</b>	<b>Tcl_UnregisterChannel</b></pre>  <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-tcl_close/">Tcl_Close</a>(3tcl), <a href="/docs/linux/man/3-tcl_openfilechannel/">Tcl_OpenFileChannel</a>(3tcl), <a href="/docs/linux/man/3-tcl_seterrno/">Tcl_SetErrno</a>(3tcl)</p> <h2>KEYWORDS</h2>
<p>channel driver, error messages, channel type</p>
