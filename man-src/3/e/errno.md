---

title: "errno(3)"
name: "errno"
section: "3"
letter: "e"
url: "/docs/linux/man/3-errno/"
description: "errno – number of last error"
---

<p>errno – number of last error</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;errno.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;errno.h&gt;</i> header file defines the integer variable <i>errno</i>, which is set by system calls and some library functions in the event of an error to indicate what went wrong.</p> <h3>errno</h3>
<p>The value in <i>errno</i> is significant only when the return value of the call indicated an error (i.e., -1 from most system calls; -1 or NULL from most library functions); a function that succeeds <i>is</i> allowed to change <i>errno</i>. The value of <i>errno</i> is never set to zero by any system call or library function.</p>
<p>For some system calls and library functions (e.g., <b><a href="/docs/linux/man/2-getpriority/">getpriority</a></b>(2)), -1 is a valid return on success. In such cases, a successful return can be distinguished from an error return by setting <i>errno</i> to zero before the call, and then, if the call returns a status that indicates that an error may have occurred, checking to see if <i>errno</i> has a nonzero value.</p>
<p><i>errno</i> is defined by the ISO C standard to be a modifiable lvalue of type <i>int</i>, and must not be explicitly declared; <i>errno</i> may be a macro. <i>errno</i> is thread-local; setting it in one thread does not affect its value in any other thread.</p> <h3>Error numbers and names</h3>
<p>Valid error numbers are all positive numbers. The <i>&lt;errno.h&gt;</i> header file defines symbolic names for each of the possible error numbers that may appear in <i>errno</i>.</p>
<p>All the error names specified by POSIX.1 must have distinct values, with the exception of <b>EAGAIN</b> and <b>EWOULDBLOCK</b>, which may be the same. On Linux, these two have the same value on all architectures.</p>
<p>The error numbers that correspond to each symbolic name vary across UNIX systems, and even across different architectures on Linux. Therefore, numeric values are not included as part of the list of error names below. The <b><a href="/docs/linux/man/3-perror/">perror</a></b>(3) and <b><a href="/docs/linux/man/3-strerror/">strerror</a></b>(3) functions can be used to convert these names to corresponding textual error messages.</p>
<p>On any particular Linux system, one can obtain a list of all symbolic error names and the corresponding error numbers using the <b><a href="/docs/linux/man/1-errno/">errno</a></b>(1) command (part of the <i>moreutils</i> package):</p>

<pre>$<b> errno -l</b>;
EPERM 1 Operation not permitted
ENOENT 2 No such file or directory
ESRCH 3 No such process
EINTR 4 Interrupted system call
EIO 5 Input/output error
...
</pre><p>The <b><a href="/docs/linux/man/1-errno/">errno</a></b>(1) command can also be used to look up individual error numbers and names, and to search for errors using strings from the error description, as in the following examples:</p>

<pre>$<b> errno 2</b>;
ENOENT 2 No such file or directory
$<b> errno ESRCH</b>;
ESRCH 3 No such process
$<b> errno -s permission</b>;
EACCES 13 Permission denied
</pre><h3>List of error names</h3>
<p>In the list of the symbolic error names below, various names are marked as follows:</p>
<dl> 
<dt><i>POSIX.1-2001</i></dt> 
<dd>The name is defined by POSIX.1-2001, and is defined in later POSIX.1 versions, unless otherwise indicated.</dd> 
<dt><i>POSIX.1-2008</i></dt> 
<dd>The name is defined in POSIX.1-2008, but was not present in earlier POSIX.1 standards.</dd> 
<dt><i>C99</i></dt> 
<dd>The name is defined by C99.</dd>
</dl>
<p>Below is a list of the symbolic error names that are defined on Linux:</p>
<dl> 
<dt><b>E2BIG</b></dt> 
<dd>Argument list too long (POSIX.1-2001).</dd> 
<dt><b>EACCES</b></dt> 
<dd>Permission denied (POSIX.1-2001).</dd> 
<dt><b>EADDRINUSE</b></dt> 
<dd>Address already in use (POSIX.1-2001).</dd> 
<dt><b>EADDRNOTAVAIL</b></dt> 
<dd>Address not available (POSIX.1-2001).</dd> 
<dt><b>EAFNOSUPPORT</b></dt> 
<dd>Address family not supported (POSIX.1-2001).</dd> 
<dt><b>EAGAIN</b></dt> 
<dd>Resource temporarily unavailable (may be the same value as <b>EWOULDBLOCK</b>) (POSIX.1-2001).</dd> 
<dt><b>EALREADY</b></dt> 
<dd>Connection already in progress (POSIX.1-2001).</dd> 
<dt><b>EBADE</b></dt> 
<dd>Invalid exchange.</dd> 
<dt><b>EBADF</b></dt> 
<dd>Bad file descriptor (POSIX.1-2001).</dd> 
<dt><b>EBADFD</b></dt> 
<dd>File descriptor in bad state.</dd> 
<dt><b>EBADMSG</b></dt> 
<dd>Bad message (POSIX.1-2001).</dd> 
<dt><b>EBADR</b></dt> 
<dd>Invalid request descriptor.</dd> 
<dt><b>EBADRQC</b></dt> 
<dd>Invalid request code.</dd> 
<dt><b>EBADSLT</b></dt> 
<dd>Invalid slot.</dd> 
<dt><b>EBUSY</b></dt> 
<dd>Device or resource busy (POSIX.1-2001).</dd> 
<dt><b>ECANCELED</b></dt> 
<dd>Operation canceled (POSIX.1-2001).</dd> 
<dt><b>ECHILD</b></dt> 
<dd>No child processes (POSIX.1-2001).</dd> 
<dt><b>ECHRNG</b></dt> 
<dd>Channel number out of range.</dd> 
<dt><b>ECOMM</b></dt> 
<dd>Communication error on send.</dd> 
<dt><b>ECONNABORTED</b></dt> 
<dd>Connection aborted (POSIX.1-2001).</dd> 
<dt><b>ECONNREFUSED</b></dt> 
<dd>Connection refused (POSIX.1-2001).</dd> 
<dt><b>ECONNRESET</b></dt> 
<dd>Connection reset (POSIX.1-2001).</dd> 
<dt><b>EDEADLK</b></dt> 
<dd>Resource deadlock avoided (POSIX.1-2001).</dd> 
<dt><b>EDEADLOCK</b></dt> 
<dd>On most architectures, a synonym for <b>EDEADLK</b>. On some architectures (e.g., Linux MIPS, PowerPC, SPARC), it is a separate error code &quot;File locking deadlock error&quot;.</dd> 
<dt><b>EDESTADDRREQ</b></dt> 
<dd>Destination address required (POSIX.1-2001).</dd> 
<dt><b>EDOM</b></dt> 
<dd>Mathematics argument out of domain of function (POSIX.1, C99).</dd> 
<dt><b>EDQUOT</b></dt> 
<dd>Disk quota exceeded (POSIX.1-2001).</dd> 
<dt><b>EEXIST</b></dt> 
<dd>File exists (POSIX.1-2001).</dd> 
<dt><b>EFAULT</b></dt> 
<dd>Bad address (POSIX.1-2001).</dd> 
<dt><b>EFBIG</b></dt> 
<dd>File too large (POSIX.1-2001).</dd> 
<dt><b>EHOSTDOWN</b></dt> 
<dd>Host is down.</dd> 
<dt><b>EHOSTUNREACH</b></dt> 
<dd>Host is unreachable (POSIX.1-2001).</dd> 
<dt><b>EHWPOISON</b></dt> 
<dd>Memory page has hardware error.</dd> 
<dt><b>EIDRM</b></dt> 
<dd>Identifier removed (POSIX.1-2001).</dd> 
<dt><b>EILSEQ</b></dt> 
<dd>Invalid or incomplete multibyte or wide character (POSIX.1, C99).</dd>
<dd>The text shown here is the glibc error description; in POSIX.1, this error is described as &quot;Illegal byte sequence&quot;.</dd></dl>
<dl> 
<dt><b>EINPROGRESS</b></dt> 
<dd>Operation in progress (POSIX.1-2001).</dd> 
<dt><b>EINTR</b></dt> 
<dd>Interrupted function call (POSIX.1-2001); see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid argument (POSIX.1-2001).</dd> 
<dt><b>EIO</b></dt> 
<dd>Input/output error (POSIX.1-2001).</dd> 
<dt><b>EISCONN</b></dt> 
<dd>Socket is connected (POSIX.1-2001).</dd> 
<dt><b>EISDIR</b></dt> 
<dd>Is a directory (POSIX.1-2001).</dd> 
<dt><b>EISNAM</b></dt> 
<dd>Is a named type file.</dd> 
<dt><b>EKEYEXPIRED</b></dt> 
<dd>Key has expired.</dd> 
<dt><b>EKEYREJECTED</b></dt> 
<dd>Key was rejected by service.</dd> 
<dt><b>EKEYREVOKED</b></dt> 
<dd>Key has been revoked.</dd> 
<dt><b>EL2HLT</b></dt> 
<dd>Level 2 halted.</dd> 
<dt><b>EL2NSYNC</b></dt> 
<dd>Level 2 not synchronized.</dd> 
<dt><b>EL3HLT</b></dt> 
<dd>Level 3 halted.</dd> 
<dt><b>EL3RST</b></dt> 
<dd>Level 3 reset.</dd> 
<dt><b>ELIBACC</b></dt> 
<dd>Cannot access a needed shared library.</dd> 
<dt><b>ELIBBAD</b></dt> 
<dd>Accessing a corrupted shared library.</dd> 
<dt><b>ELIBMAX</b></dt> 
<dd>Attempting to link in too many shared libraries.</dd> 
<dt><b>ELIBSCN</b></dt> 
<dd>.lib section in a.out corrupted</dd> 
<dt><b>ELIBEXEC</b></dt> 
<dd>Cannot exec a shared library directly.</dd> 
<dt><b>ELNRNG</b></dt> 
<dd>Link number out of range.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>Too many levels of symbolic links (POSIX.1-2001).</dd> 
<dt><b>EMEDIUMTYPE</b></dt> 
<dd>Wrong medium type.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>Too many open files (POSIX.1-2001). Commonly caused by exceeding the <b>RLIMIT_NOFILE</b> resource limit described in <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2). Can also be caused by exceeding the limit specified in <i>/proc/sys/fs/nr_open</i>.</dd> 
<dt><b>EMLINK</b></dt> 
<dd>Too many links (POSIX.1-2001).</dd> 
<dt><b>EMSGSIZE</b></dt> 
<dd>Message too long (POSIX.1-2001).</dd> 
<dt><b>EMULTIHOP</b></dt> 
<dd>Multihop attempted (POSIX.1-2001).</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>Filename too long (POSIX.1-2001).</dd> 
<dt><b>ENETDOWN</b></dt> 
<dd>Network is down (POSIX.1-2001).</dd> 
<dt><b>ENETRESET</b></dt> 
<dd>Connection aborted by network (POSIX.1-2001).</dd> 
<dt><b>ENETUNREACH</b></dt> 
<dd>Network unreachable (POSIX.1-2001).</dd> 
<dt><b>ENFILE</b></dt> 
<dd>Too many open files in system (POSIX.1-2001). On Linux, this is probably a result of encountering the <i>/proc/sys/fs/file-max</i> limit (see <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)).</dd> 
<dt><b>ENOANO</b></dt> 
<dd>No anode.</dd> 
<dt><b>ENOBUFS</b></dt> 
<dd>No buffer space available (POSIX.1 (XSI STREAMS option)).</dd> 
<dt><b>ENODATA</b></dt> 
<dd>The named attribute does not exist, or the process has no access to this attribute; see <b><a href="/docs/linux/man/7-xattr/">xattr</a></b>(7).</dd>
<dd>In POSIX.1-2001 (XSI STREAMS option), this error was described as &quot;No message is available on the STREAM head read queue&quot;.</dd></dl>
<dl> 
<dt><b>ENODEV</b></dt> 
<dd>No such device (POSIX.1-2001).</dd> 
<dt><b>ENOENT</b></dt> 
<dd>No such file or directory (POSIX.1-2001).</dd>
<dd>Typically, this error results when a specified pathname does not exist, or one of the components in the directory prefix of a pathname does not exist, or the specified pathname is a dangling symbolic link.</dd></dl>
<dl> 
<dt><b>ENOEXEC</b></dt> 
<dd>Exec format error (POSIX.1-2001).</dd> 
<dt><b>ENOKEY</b></dt> 
<dd>Required key not available.</dd> 
<dt><b>ENOLCK</b></dt> 
<dd>No locks available (POSIX.1-2001).</dd> 
<dt><b>ENOLINK</b></dt> 
<dd>Link has been severed (POSIX.1-2001).</dd> 
<dt><b>ENOMEDIUM</b></dt> 
<dd>No medium found.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Not enough space/cannot allocate memory (POSIX.1-2001).</dd> 
<dt><b>ENOMSG</b></dt> 
<dd>No message of the desired type (POSIX.1-2001).</dd> 
<dt><b>ENONET</b></dt> 
<dd>Machine is not on the network.</dd> 
<dt><b>ENOPKG</b></dt> 
<dd>Package not installed.</dd> 
<dt><b>ENOPROTOOPT</b></dt> 
<dd>Protocol not available (POSIX.1-2001).</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>No space left on device (POSIX.1-2001).</dd> 
<dt><b>ENOSR</b></dt> 
<dd>No STREAM resources (POSIX.1 (XSI STREAMS option)).</dd> 
<dt><b>ENOSTR</b></dt> 
<dd>Not a STREAM (POSIX.1 (XSI STREAMS option)).</dd> 
<dt><b>ENOSYS</b></dt> 
<dd>Function not implemented (POSIX.1-2001).</dd> 
<dt><b>ENOTBLK</b></dt> 
<dd>Block device required.</dd> 
<dt><b>ENOTCONN</b></dt> 
<dd>The socket is not connected (POSIX.1-2001).</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>Not a directory (POSIX.1-2001).</dd> 
<dt><b>ENOTEMPTY</b></dt> 
<dd>Directory not empty (POSIX.1-2001).</dd> 
<dt><b>ENOTRECOVERABLE</b></dt> 
<dd>State not recoverable (POSIX.1-2008).</dd> 
<dt><b>ENOTSOCK</b></dt> 
<dd>Not a socket (POSIX.1-2001).</dd> 
<dt><b>ENOTSUP</b></dt> 
<dd>Operation not supported (POSIX.1-2001).</dd> 
<dt><b>ENOTTY</b></dt> 
<dd>Inappropriate I/O control operation (POSIX.1-2001).</dd> 
<dt><b>ENOTUNIQ</b></dt> 
<dd>Name not unique on network.</dd> 
<dt><b>ENXIO</b></dt> 
<dd>No such device or address (POSIX.1-2001).</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>Operation not supported (POSIX.1-2001). According to POSIX.1 this is &quot;Operation not supported on socket&quot;, but on Linux it effectively means just &quot;Operation not supported&quot;.</dd>
<dd>(<b>ENOTSUP</b> and <b>EOPNOTSUPP</b> have the same value on Linux.)</dd></dl>
<dl> 
<dt><b>EOVERFLOW</b></dt> 
<dd>Value too large to be stored in data type (POSIX.1-2001).</dd> 
<dt><b>EOWNERDEAD</b></dt> 
<dd>Owner died (POSIX.1-2008).</dd> 
<dt><b>EPERM</b></dt> 
<dd>Operation not permitted (POSIX.1-2001).</dd> 
<dt><b>EPFNOSUPPORT</b></dt> 
<dd>Protocol family not supported.</dd> 
<dt><b>EPIPE</b></dt> 
<dd>Broken pipe (POSIX.1-2001).</dd> 
<dt><b>EPROTO</b></dt> 
<dd>Protocol error (POSIX.1-2001).</dd> 
<dt><b>EPROTONOSUPPORT</b></dt> 
<dd>Protocol not supported (POSIX.1-2001).</dd> 
<dt><b>EPROTOTYPE</b></dt> 
<dd>Protocol wrong type for socket (POSIX.1-2001).</dd> 
<dt><b>ERANGE</b></dt> 
<dd>Result too large (POSIX.1, C99).</dd> 
<dt><b>EREMCHG</b></dt> 
<dd>Remote address changed.</dd> 
<dt><b>EREMOTE</b></dt> 
<dd>Object is remote.</dd> 
<dt><b>EREMOTEIO</b></dt> 
<dd>Remote I/O error.</dd> 
<dt><b>ERESTART</b></dt> 
<dd>Interrupted system call should be restarted.</dd> 
<dt><b>ERFKILL</b></dt> 
<dd>Operation not possible due to RF-kill.</dd> 
<dt><b>EROFS</b></dt> 
<dd>Read-only filesystem (POSIX.1-2001).</dd> 
<dt><b>ESHUTDOWN</b></dt> 
<dd>Cannot send after transport endpoint shutdown.</dd> 
<dt><b>ESPIPE</b></dt> 
<dd>Invalid seek (POSIX.1-2001).</dd> 
<dt><b>ESOCKTNOSUPPORT</b></dt> 
<dd>Socket type not supported.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>No such process (POSIX.1-2001).</dd> 
<dt><b>ESTALE</b></dt> 
<dd>Stale file handle (POSIX.1-2001).</dd>
<dd>This error can occur for NFS and for other filesystems.</dd></dl>
<dl> 
<dt><b>ESTRPIPE</b></dt> 
<dd>Streams pipe error.</dd> 
<dt><b>ETIME</b></dt> 
<dd>Timer expired (POSIX.1 (XSI STREAMS option)).</dd>
<dd>(POSIX.1 says &quot;STREAM <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) timeout&quot;.)</dd></dl>
<dl> 
<dt><b>ETIMEDOUT</b></dt> 
<dd>Connection timed out (POSIX.1-2001).</dd> 
<dt><b>ETOOMANYREFS</b></dt> 
<dd>Too many references: cannot splice.</dd> 
<dt><b>ETXTBSY</b></dt> 
<dd>Text file busy (POSIX.1-2001).</dd> 
<dt><b>EUCLEAN</b></dt> 
<dd>Structure needs cleaning.</dd> 
<dt><b>EUNATCH</b></dt> 
<dd>Protocol driver not attached.</dd> 
<dt><b>EUSERS</b></dt> 
<dd>Too many users.</dd> 
<dt><b>EWOULDBLOCK</b></dt> 
<dd>Operation would block (may be same value as <b>EAGAIN</b>) (POSIX.1-2001).</dd> 
<dt><b>EXDEV</b></dt> 
<dd>Invalid cross-device link (POSIX.1-2001).</dd> 
<dt><b>EXFULL</b></dt> 
<dd>Exchange full.</dd>
</dl> <h2>NOTES</h2>
<p>A common mistake is to do</p>

<pre>if (somecall() == -1) {
    printf(&quot;somecall() failed\n&quot;);
    if (errno == ...) { ...; }
}
</pre><p>where <i>errno</i> no longer needs to have the value it had upon return from <i>somecall</i>() (i.e., it may have been changed by the <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3)). If the value of <i>errno</i> should be preserved across a library call, it must be saved:</p>

<pre>if (somecall() == -1) {
    int errsv = errno;
    printf(&quot;somecall() failed\n&quot;);
    if (errsv == ...) { ...; }
}
</pre><p>Note that the POSIX threads APIs do <i>not</i> set <i>errno</i> on error. Instead, on failure they return an error number as the function result. These error numbers have the same meanings as the error numbers returned in <i>errno</i> by other APIs.</p>
<p>On some ancient systems, <i>&lt;errno.h&gt;</i> was not present or did not declare <i>errno</i>, so that it was necessary to declare <i>errno</i> manually (i.e., <i>extern int errno</i>). <b>Do not do this</b>. It long ago ceased to be necessary, and it will cause problems with modern versions of the C library.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-errno/">errno</a></b>(1), <b><a href="/docs/linux/man/3-err/">err</a></b>(3), <b><a href="/docs/linux/man/3-error/">error</a></b>(3), <b><a href="/docs/linux/man/3-perror/">perror</a></b>(3), <b><a href="/docs/linux/man/3-strerror/">strerror</a></b>(3)</p>
