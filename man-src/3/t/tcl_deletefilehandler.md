---
title: "tcl_deletefilehandler(3)"
name: "tcl_deletefilehandler"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_deletefilehandler/"
description: "Tcl_CreateFileHandler, Tcl_DeleteFileHandler – associate procedure callbacks with files or devices (Unix only)"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_CreateFileHandler, Tcl_DeleteFileHandler - associate procedure callbacks with files or devices (Unix only)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
Tcl_CreateFileHandler(fd, mask, proc, clientData)
Tcl_DeleteFileHandler(fd)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>int <i>fd</i> (in)</dt> 
<dd>Unix file descriptor for an open file or device.</dd> 
<dt>int <i>mask</i> (in)</dt> 
<dd>Conditions under which <i>proc</i> should be called: OR-ed combination of <b>TCL_READABLE</b>, <b>TCL_WRITABLE</b>, and <b>TCL_EXCEPTION</b>. May be set to 0 to temporarily disable a handler.</dd> 
<dt>Tcl_FileProc <i>*proc</i> (in)</dt> 
<dd>Procedure to invoke whenever the file or device indicated by <i>file</i> meets the conditions specified by <i>mask</i>.</dd> 
<dt>ClientData <i>clientData</i> (in)</dt> 
<dd>Arbitrary one-word value to pass to <i>proc</i>. <pre>    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tcl_CreateFileHandler</b> arranges for <i>proc</i> to be invoked in the future whenever I/O becomes possible on a file or an exceptional condition exists for the file. The file is indicated by <i>fd</i>, and the conditions of interest are indicated by <i>mask</i>. For example, if <i>mask</i> is <b>TCL_READABLE</b>, <i>proc</i> will be called when the file is readable. The callback to <i>proc</i> is made by <b>Tcl_DoOneEvent</b>, so <b>Tcl_CreateFileHandler</b> is only useful in programs that dispatch events through <b>Tcl_DoOneEvent</b> or through Tcl commands such as <b>vwait</b>.</p>
<p><i>Proc</i> should have arguments and result that match the type <b>Tcl_FileProc</b>:</p>
 <pre>typedef void <b>Tcl_FileProc</b>(
        ClientData <i>clientData</i>,
        int <i>mask</i>);</pre> <p>The <i>clientData</i> parameter to <i>proc</i> is a copy of the <i>clientData</i> argument given to <b>Tcl_CreateFileHandler</b> when the callback was created. Typically, <i>clientData</i> points to a data structure containing application-specific information about the file. <i>Mask</i> is an integer mask indicating which of the requested conditions actually exists for the file; it will contain a subset of the bits in the <i>mask</i> argument to <b>Tcl_CreateFileHandler</b>.</p>
<p>There may exist only one handler for a given file at a given time. If <b>Tcl_CreateFileHandler</b> is called when a handler already exists for <i>fd</i>, then the new callback replaces the information that was previously recorded.</p>
<p><b>Tcl_DeleteFileHandler</b> may be called to delete the file handler for <i>fd</i>; if no handler exists for the file given by <i>fd</i> then the procedure has no effect.</p>
<p>The purpose of file handlers is to enable an application to respond to events while waiting for files to become ready for I/O. For this to work correctly, the application may need to use non-blocking I/O operations on the files for which handlers are declared. Otherwise the application may block if it reads or writes too much data; while waiting for the I/O to complete the application will not be able to service other events. Use <b>Tcl_SetChannelOption</b> with <b>-blocking</b> to set the channel into blocking or nonblocking mode as required.</p>
<p>Note that these interfaces are only supported by the Unix implementation of the Tcl notifier.</p> <h2>SEE ALSO</h2>
<p>fileevent(3tcl), <a href="/docs/linux/man/3-tcl_createtimerhandler/">Tcl_CreateTimerHandler</a>(3tcl), <a href="/docs/linux/man/3-tcl_dowhenidle/">Tcl_DoWhenIdle</a>(3tcl)</p> <h2>KEYWORDS</h2>
<p>callback, file, handler</p>
