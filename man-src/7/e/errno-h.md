---
title: "errno.h(7)"
name: "errno-h"
section: "7"
letter: "e"
url: "/docs/linux/man/7-errno-h/"
description: "errno.h – system error numbers"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>errno.h – system error numbers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;errno.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Some of the functionality described on this reference page extends the ISO C standard. Any conflict between the requirements described here and the ISO C standard is unintentional. This volume of POSIX.1‐2017 defers to the ISO C standard.</p>
<p>The ISO C standard only requires the symbols <b>[EDOM]</b>, <b>[EILSEQ]</b>, and <b>[ERANGE]</b> to be defined.</p>
<p>The <i>&lt;errno.h&gt;</i> header shall provide a declaration or definition for <i>errno</i>. The symbol <i>errno</i> shall expand to a modifiable lvalue of type <b>int</b>. It is unspecified whether <i>errno</i> is a macro or an identifier declared with external linkage. If a macro definition is suppressed in order to access an actual object, or a program defines an identifier with the name <i>errno</i>, the behavior is undefined.</p>
<p>The <i>&lt;errno.h&gt;</i> header shall define the following macros which shall expand to integer constant expressions with type <b>int</b>, distinct positive values (except as noted below), and which shall be suitable for use in <b>#if</b> preprocessing directives:</p>
<dl> 
<dt><b>E2BIG</b></dt> 
<dd>Argument list too long.</dd> 
<dt><b>EACCES</b></dt> 
<dd>Permission denied.</dd> 
<dt><b>EADDRINUSE</b></dt> 
<dd>Address in use.</dd> 
<dt><b>EADDRNOTAVAIL</b></dt> 
<dd>Address not available.</dd> 
<dt><b>EAFNOSUPPORT</b></dt> 
<dd>Address family not supported.</dd> 
<dt><b>EAGAIN</b></dt> 
<dd>Resource unavailable, try again (may be the same value as <b>[EWOULDBLOCK]</b>).</dd> 
<dt><b>EALREADY</b></dt> 
<dd>Connection already in progress.</dd> 
<dt><b>EBADF</b></dt> 
<dd>Bad file descriptor.</dd> 
<dt><b>EBADMSG</b></dt> 
<dd>Bad message.</dd> 
<dt><b>EBUSY</b></dt> 
<dd>Device or resource busy.</dd> 
<dt><b>ECANCELED</b></dt> 
<dd>Operation canceled.</dd> 
<dt><b>ECHILD</b></dt> 
<dd>No child processes.</dd> 
<dt><b>ECONNABORTED</b></dt> 
<dd>Connection aborted.</dd> 
<dt><b>ECONNREFUSED</b></dt> 
<dd>Connection refused.</dd> 
<dt><b>ECONNRESET</b></dt> 
<dd>Connection reset.</dd> 
<dt><b>EDEADLK</b></dt> 
<dd>Resource deadlock would occur.</dd> 
<dt><b>EDESTADDRREQ</b></dt> 
<dd>Destination address required.</dd> 
<dt><b>EDOM</b></dt> 
<dd>Mathematics argument out of domain of function.</dd> 
<dt><b>EDQUOT</b></dt> 
<dd>Reserved.</dd> 
<dt><b>EEXIST</b></dt> 
<dd>File exists.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>Bad address.</dd> 
<dt><b>EFBIG</b></dt> 
<dd>File too large.</dd> 
<dt><b>EHOSTUNREACH</b></dt> 
<dd>Host is unreachable.</dd> 
<dt><b>EIDRM</b></dt> 
<dd>Identifier removed.</dd> 
<dt><b>EILSEQ</b></dt> 
<dd>Illegal byte sequence.</dd> 
<dt><b>EINPROGRESS</b></dt> 
<dd>Operation in progress.</dd> 
<dt><b>EINTR</b></dt> 
<dd>Interrupted function.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid argument.</dd> 
<dt><b>EIO</b></dt> 
<dd>I/O error.</dd> 
<dt><b>EISCONN</b></dt> 
<dd>Socket is connected.</dd> 
<dt><b>EISDIR</b></dt> 
<dd>Is a directory.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>Too many levels of symbolic links.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>File descriptor value too large.</dd> 
<dt><b>EMLINK</b></dt> 
<dd>Too many links.</dd> 
<dt><b>EMSGSIZE</b></dt> 
<dd>Message too large.</dd> 
<dt><b>EMULTIHOP</b></dt> 
<dd>Reserved.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>Filename too long.</dd> 
<dt><b>ENETDOWN</b></dt> 
<dd>Network is down.</dd> 
<dt><b>ENETRESET</b></dt> 
<dd>Connection aborted by network.</dd> 
<dt><b>ENETUNREACH</b></dt> 
<dd>Network unreachable.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>Too many files open in system.</dd> 
<dt><b>ENOBUFS</b></dt> 
<dd>No buffer space available.</dd> 
<dt><b>ENODATA</b></dt> 
<dd>No message is available on the STREAM head read queue.</dd> 
<dt><b>ENODEV</b></dt> 
<dd>No such device.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>No such file or directory.</dd> 
<dt><b>ENOEXEC</b></dt> 
<dd>Executable file format error.</dd> 
<dt><b>ENOLCK</b></dt> 
<dd>No locks available.</dd> 
<dt><b>ENOLINK</b></dt> 
<dd>Reserved.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Not enough space.</dd> 
<dt><b>ENOMSG</b></dt> 
<dd>No message of the desired type.</dd> 
<dt><b>ENOPROTOOPT</b></dt> 
<dd>Protocol not available.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>No space left on device.</dd> 
<dt><b>ENOSR</b></dt> 
<dd>No STREAM resources.</dd> 
<dt><b>ENOSTR</b></dt> 
<dd>Not a STREAM.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd>Functionality not supported.</dd> 
<dt><b>ENOTCONN</b></dt> 
<dd>The socket is not connected.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>Not a directory or a symbolic link to a directory.</dd> 
<dt><b>ENOTEMPTY</b></dt> 
<dd>Directory not empty.</dd> 
<dt><b>ENOTRECOVERABLE</b></dt> 
<dd>State not recoverable.</dd> 
<dt><b>ENOTSOCK</b></dt> 
<dd>Not a socket.</dd> 
<dt><b>ENOTSUP</b></dt> 
<dd>Not supported (may be the same value as <b>[EOPNOTSUPP]</b>).</dd> 
<dt><b>ENOTTY</b></dt> 
<dd>Inappropriate I/O control operation.</dd> 
<dt><b>ENXIO</b></dt> 
<dd>No such device or address.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>Operation not supported on socket (may be the same value as <b>[ENOTSUP]</b>).</dd> 
<dt><b>EOVERFLOW</b></dt> 
<dd>Value too large to be stored in data type.</dd> 
<dt><b>EOWNERDEAD</b></dt> 
<dd>Previous owner died.</dd> 
<dt><b>EPERM</b></dt> 
<dd>Operation not permitted.</dd> 
<dt><b>EPIPE</b></dt> 
<dd>Broken pipe.</dd> 
<dt><b>EPROTO</b></dt> 
<dd>Protocol error.</dd> 
<dt><b>EPROTONOSUPPORT</b></dt> 
<dd>Protocol not supported.</dd> 
<dt><b>EPROTOTYPE</b></dt> 
<dd>Protocol wrong type for socket.</dd> 
<dt><b>ERANGE</b></dt> 
<dd>Result too large.</dd> 
<dt><b>EROFS</b></dt> 
<dd>Read-only file system.</dd> 
<dt><b>ESPIPE</b></dt> 
<dd>Invalid seek.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>No such process.</dd> 
<dt><b>ESTALE</b></dt> 
<dd>Reserved.</dd> 
<dt><b>ETIME</b></dt> 
<dd>Stream <i>ioctl</i>() timeout.</dd> 
<dt><b>ETIMEDOUT</b></dt> 
<dd>Connection timed out.</dd> 
<dt><b>ETXTBSY</b></dt> 
<dd>Text file busy.</dd> 
<dt><b>EWOULDBLOCK</b></dt> 
<dd>Operation would block (may be the same value as <b>[EAGAIN]</b>).</dd> 
<dt><b>EXDEV</b></dt> 
<dd>Cross-device link.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>Additional error numbers may be defined on conforming systems; see the System Interfaces volume of POSIX.1‐2017.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>The System Interfaces volume of POSIX.1‐2017, <i>Section 2.3</i>, <i>Error Numbers</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
