---
title: "sys_socket.h(7)"
name: "sys_socket-h"
section: "7"
letter: "s"
url: "/docs/linux/man/7-sys_socket-h/"
description: "sys/socket.h – main sockets header"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>sys/socket.h – main sockets header</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;sys/socket.h&gt;</i> header shall define the <b>socklen_t</b> type, which is an integer type of width of at least 32 bits; see APPLICATION USAGE.</p>
<p>The <i>&lt;sys/socket.h&gt;</i> header shall define the <b>sa_family_t</b> unsigned integer type.</p>
<p>The <i>&lt;sys/socket.h&gt;</i> header shall define the <b>sockaddr</b> structure, which shall include at least the following members:</p>
 <pre>sa_family_t  sa_family  Address family.
char         sa_data[]  Socket address (variable-length data).</pre> <p>The <b>sockaddr</b> structure is used to define a socket address which is used in the <i>bind</i>(), <i>connect</i>(), <i>getpeername</i>(), <i>getsockname</i>(), <i>recvfrom</i>(), and <i>sendto</i>() functions.</p>
<p>The <i>&lt;sys/socket.h&gt;</i> header shall define the <b>sockaddr_storage</b> structure, which shall be:</p>
<dl> 
<dt> *</dt> 
<dd>Large enough to accommodate all supported protocol-specific address structures</dd> 
<dt> *</dt> 
<dd>Aligned at an appropriate boundary so that pointers to it can be cast as pointers to protocol-specific address structures and used to access the fields of those structures without alignment problems</dd>
</dl>
<p>The <b>sockaddr_storage</b> structure shall include at least the following members:</p>
 <pre>sa_family_t   ss_family</pre> <p>When a pointer to a <b>sockaddr_storage</b> structure is cast as a pointer to a <b>sockaddr</b> structure, the <i>ss_family</i> field of the <b>sockaddr_storage</b> structure shall map onto the <i>sa_family</i> field of the <b>sockaddr</b> structure. When a pointer to a <b>sockaddr_storage</b> structure is cast as a pointer to a protocol-specific address structure, the <i>ss_family</i> field shall map onto a field of that structure that is of type <b>sa_family_t</b> and that identifies the protocol's address family.</p>
<p>The <i>&lt;sys/socket.h&gt;</i> header shall define the <b>msghdr</b> structure, which shall include at least the following members:</p>
 <pre>void          *msg_name        Optional address.
socklen_t      msg_namelen     Size of address.
struct iovec  *msg_iov         Scatter/gather array.
int            msg_iovlen      Members in <i>msg_iov</i>.
void          *msg_control     Ancillary data; see below.
socklen_t      msg_controllen  Ancillary data buffer <i>len</i>.
int            msg_flags       Flags on received message.</pre> <p>The <b>msghdr</b> structure is used to minimize the number of directly supplied parameters to the <i>recvmsg</i>() and <i>sendmsg</i>() functions. This structure is used as a <i>value</i>‐<i>result</i> parameter in the <i>recvmsg</i>() function and <i>value</i> only for the <i>sendmsg</i>() function.</p>
<p>The <i>&lt;sys/socket.h&gt;</i> header shall define the <b>iovec</b> structure as described in <i>&lt;sys/uio.h&gt;</i>.</p>
<p>The <i>&lt;sys/socket.h&gt;</i> header shall define the <b>cmsghdr</b> structure, which shall include at least the following members:</p>
 <pre>socklen_t  cmsg_len    Data byte count, including the <b>cmsghdr</b>.
int        cmsg_level  Originating protocol.
int        cmsg_type   Protocol-specific type.</pre> <p>The <b>cmsghdr</b> structure is used for storage of ancillary data object information.</p>
<p>Ancillary data consists of a sequence of pairs, each consisting of a <b>cmsghdr</b> structure followed by a data array. The data array contains the ancillary data message, and the <b>cmsghdr</b> structure contains descriptive information that allows an application to correctly parse the data.</p>
<p>The values for <i>cmsg_level</i> shall be legal values for the <i>level</i> argument to the <i>getsockopt</i>() and <i>setsockopt</i>() functions. The system documentation shall specify the <i>cmsg_type</i> definitions for the supported protocols.</p>
<p>Ancillary data is also possible at the socket level. The <i>&lt;sys/socket.h&gt;</i> header shall define the following symbolic constant for use as the <i>cmsg_type</i> value when <i>cmsg_level</i> is SOL_SOCKET:</p>
<dl> 
<dt>SCM_RIGHTS</dt> 
<dd>Indicates that the data array contains the access rights to be sent or received.</dd>
</dl>
<p>The <i>&lt;sys/socket.h&gt;</i> header shall define the following macros to gain access to the data arrays in the ancillary data associated with a message header:</p>
<dl> 
<dt>CMSG_DATA(<i>cmsg</i>)</dt> 
<dd>If the argument is a pointer to a <b>cmsghdr</b> structure, this macro shall return an unsigned character pointer to the data array associated with the <b>cmsghdr</b> structure.</dd> 
<dt>CMSG_NXTHDR(<i>mhdr,cmsg</i>)</dt> 
<dd>If the first argument is a pointer to a <b>msghdr</b> structure and the second argument is a pointer to a <b>cmsghdr</b> structure in the ancillary data pointed to by the <i>msg_control</i> field of that <b>msghdr</b> structure, this macro shall return a pointer to the next <b>cmsghdr</b> structure, or a null pointer if this structure is the last <b>cmsghdr</b> in the ancillary data.</dd> 
<dt>CMSG_FIRSTHDR(<i>mhdr</i>)</dt> 
<dd>If the argument is a pointer to a <b>msghdr</b> structure, this macro shall return a pointer to the first <b>cmsghdr</b> structure in the ancillary data associated with this <b>msghdr</b> structure, or a null pointer if there is no ancillary data associated with the <b>msghdr</b> structure.</dd>
</dl>
<p>The <i>&lt;sys/socket.h&gt;</i> header shall define the <b>linger</b> structure, which shall include at least the following members:</p>
 <pre>int  l_onoff   Indicates whether linger option is enabled.
int  l_linger  Linger time, in seconds.</pre> <p>The <i>&lt;sys/socket.h&gt;</i> header shall define the following symbolic constants with distinct values:</p>
<dl> 
<dt>SOCK_DGRAM</dt> 
<dd>Datagram socket.</dd> 
<dt>SOCK_RAW</dt> 
<dd>Raw Protocol Interface.</dd> 
<dt>SOCK_SEQPACKET</dt> 
<dd>Sequenced-packet socket.</dd> 
<dt>SOCK_STREAM</dt> 
<dd>Byte-stream socket.</dd>
</dl>
<p>The <i>&lt;sys/socket.h&gt;</i> header shall define the following symbolic constant for use as the <i>level</i> argument of <i>setsockopt</i>() and <i>getsockopt</i>().</p>
<dl> 
<dt>SOL_SOCKET</dt> 
<dd>Options to be accessed at socket level, not protocol level.</dd>
</dl>
<p>The <i>&lt;sys/socket.h&gt;</i> header shall define the following symbolic constants with distinct values for use as the <i>option_name</i> argument in <i>getsockopt</i>() or <i>setsockopt</i>() calls (see the System Interfaces volume of POSIX.1‐2017, <i>Section 2.10.16</i>, <i>Use of Options</i>):</p>
<dl> 
<dt>SO_ACCEPTCONN</dt> 
<dd>Socket is accepting connections.</dd> 
<dt>SO_BROADCAST</dt> 
<dd>Transmission of broadcast messages is supported.</dd> 
<dt>SO_DEBUG</dt> 
<dd>Debugging information is being recorded.</dd> 
<dt>SO_DONTROUTE</dt> 
<dd>Bypass normal routing.</dd> 
<dt>SO_ERROR</dt> 
<dd>Socket error status.</dd> 
<dt>SO_KEEPALIVE</dt> 
<dd>Connections are kept alive with periodic messages.</dd> 
<dt>SO_LINGER</dt> 
<dd>Socket lingers on close.</dd> 
<dt>SO_OOBINLINE</dt> 
<dd>Out-of-band data is transmitted in line.</dd> 
<dt>SO_RCVBUF</dt> 
<dd>Receive buffer size.</dd> 
<dt>SO_RCVLOWAT</dt> 
<dd>Receive ``low water mark''.</dd> 
<dt>SO_RCVTIMEO</dt> 
<dd>Receive timeout.</dd> 
<dt>SO_REUSEADDR</dt> 
<dd>Reuse of local addresses is supported.</dd> 
<dt>SO_SNDBUF</dt> 
<dd>Send buffer size.</dd> 
<dt>SO_SNDLOWAT</dt> 
<dd>Send ``low water mark''.</dd> 
<dt>SO_SNDTIMEO</dt> 
<dd>Send timeout.</dd> 
<dt>SO_TYPE</dt> 
<dd>Socket type.</dd>
</dl>
<p>The <i>&lt;sys/socket.h&gt;</i> header shall define the following symbolic constant for use as the maximum <i>backlog</i> queue length which may be specified by the <i>backlog</i> field of the <i>listen</i>() function:</p>
<dl> 
<dt>SOMAXCONN</dt> 
<dd>The maximum <i>backlog</i> queue length.</dd>
</dl>
<p>The <i>&lt;sys/socket.h&gt;</i> header shall define the following symbolic constants with distinct values for use as the valid values for the <i>msg_flags</i> field in the <b>msghdr</b> structure, or the <i>flags</i> parameter in <i>recv</i>(), <i>recvfrom</i>(), <i>recvmsg</i>(), <i>send</i>(), <i>sendmsg</i>(), or <i>sendto</i>() calls:</p>
<dl> 
<dt>MSG_CTRUNC</dt> 
<dd>Control data truncated.</dd> 
<dt>MSG_DONTROUTE</dt> 
<dd>Send without using routing tables.</dd> 
<dt>MSG_EOR</dt> 
<dd>Terminates a record (if supported by the protocol).</dd> 
<dt>MSG_OOB</dt> 
<dd>Out-of-band data.</dd> 
<dt>MSG_NOSIGNAL</dt> 
<dd>No SIGPIPE generated when an attempt to send is made on a stream-oriented socket that is no longer connected.</dd> 
<dt>MSG_PEEK</dt> 
<dd>Leave received data in queue.</dd> 
<dt>MSG_TRUNC</dt> 
<dd>Normal data truncated.</dd> 
<dt>MSG_WAITALL</dt> 
<dd>Attempt to fill the read buffer.</dd>
</dl>
<p>The <i>&lt;sys/socket.h&gt;</i> header shall define the following symbolic constants with distinct values:</p>
<dl> 
<dt>AF_INET</dt> 
<dd>Internet domain sockets for use with IPv4 addresses.</dd> 
<dt>AF_INET6</dt> 
<dd>Internet domain sockets for use with IPv6 addresses.</dd> 
<dt>AF_UNIX</dt> 
<dd>UNIX domain sockets.</dd> 
<dt>AF_UNSPEC</dt> 
<dd>Unspecified.</dd>
</dl>
<p>The value of AF_UNSPEC shall be 0.</p>
<p>The <i>&lt;sys/socket.h&gt;</i> header shall define the following symbolic constants with distinct values:</p>
<dl> 
<dt>SHUT_RD</dt> 
<dd>Disables further receive operations.</dd> 
<dt>SHUT_RDWR</dt> 
<dd>Disables further send and receive operations.</dd> 
<dt>SHUT_WR</dt> 
<dd>Disables further send operations.</dd>
</dl>
<p>The <i>&lt;sys/socket.h&gt;</i> header shall define the <b>size_t</b> and <b>ssize_t</b> types as described in <i>&lt;sys/types.h&gt;</i>.</p>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>int     accept(int, struct sockaddr *restrict, socklen_t *restrict);
int     bind(int, const struct sockaddr *, socklen_t);
int     connect(int, const struct sockaddr *, socklen_t);
int     getpeername(int, struct sockaddr *restrict, socklen_t *restrict);
int     getsockname(int, struct sockaddr *restrict, socklen_t *restrict);
int     getsockopt(int, int, int, void *restrict, socklen_t *restrict);
int     listen(int, int);
ssize_t recv(int, void *, size_t, int);
ssize_t recvfrom(int, void *restrict, size_t, int,
        struct sockaddr *restrict, socklen_t *restrict);
ssize_t recvmsg(int, struct msghdr *, int);
ssize_t send(int, const void *, size_t, int);
ssize_t sendmsg(int, const struct msghdr *, int);
ssize_t sendto(int, const void *, size_t, int, const struct sockaddr *,
        socklen_t);
int     setsockopt(int, int, int, const void *, socklen_t);
int     shutdown(int, int);
int     sockatmark(int);
int     socket(int, int, int);
int     socketpair(int, int, int, int [2]);</pre> <p>Inclusion of <i>&lt;sys/socket.h&gt;</i> may also make visible all symbols from <i>&lt;sys/uio.h&gt;</i>.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>To forestall portability problems, it is recommended that applications not use values larger than 231 -1 for the <b>socklen_t</b> type.</p>
<p>The <b>sockaddr_storage</b> structure solves the problem of declaring storage for automatic variables which is both large enough and aligned enough for storing the socket address data structure of any family. For example, code with a file descriptor and without the context of the address family can pass a pointer to a variable of this type, where a pointer to a socket address structure is expected in calls such as <i>getpeername</i>(), and determine the address family by accessing the received content after the call.</p>
<p>The example below illustrates a data structure which aligns on a 64-bit boundary. An implementation-defined field <i>_ss_align</i> following <i>_ss_pad1</i> is used to force a 64-bit alignment which covers proper alignment good enough for needs of at least <b>sockaddr_in6</b> (IPv6) and <b>sockaddr_in</b> (IPv4) address data structures. The size of padding field <i>_ss_pad1</i> depends on the chosen alignment boundary. The size of padding field <i>_ss_pad2</i> depends on the value of overall size chosen for the total size of the structure. This size and alignment are represented in the above example by implementation-defined (not required) constants _SS_MAXSIZE (chosen value 128) and _SS_ALIGNMENT (with chosen value 8). Constants _SS_PAD1SIZE (derived value 6) and _SS_PAD2SIZE (derived value 112) are also for illustration and not required. The implementation-defined definitions and structure field names above start with an &lt;underscore&gt; to denote implementation private name space. Portable code is not expected to access or reference those fields or constants.</p>
 <pre>/*
 *  Desired design of maximum size and alignment.
 */
#define _SS_MAXSIZE 128
    /* Implementation-defined maximum size. */
#define _SS_ALIGNSIZE (sizeof(int64_t))
    /* Implementation-defined desired alignment. */</pre>
<pre>/*
 *  Definitions used for sockaddr_storage structure paddings design.
 */
#define _SS_PAD1SIZE (_SS_ALIGNSIZE - sizeof(sa_family_t))
#define _SS_PAD2SIZE (_SS_MAXSIZE - (sizeof(sa_family_t)+ \
                      _SS_PAD1SIZE + _SS_ALIGNSIZE))
struct sockaddr_storage {
    sa_family_t  ss_family;  /* Address family. */
/*
 *  Following fields are implementation-defined.
 */
    char _ss_pad1[_SS_PAD1SIZE];
        /* 6-byte pad; this is to make implementation-defined
           pad up to alignment field that follows explicit in
           the data structure. */
    int64_t _ss_align;  /* Field to force desired structure
                           storage alignment. */
    char _ss_pad2[_SS_PAD2SIZE];
        /* 112-byte pad to achieve desired size,
           _SS_MAXSIZE value minus size of ss_family
           __ss_pad1, __ss_align fields is 112. */
};</pre> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;sys_types.h&gt;</b></i>, <i><b>&lt;sys_uio.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>accept</i>()</i>, <i><i>bind</i>()</i>, <i><i>connect</i>()</i>, <i><i>getpeername</i>()</i>, <i><i>getsockname</i>()</i>, <i><i>getsockopt</i>()</i>, <i><i>listen</i>()</i>, <i><i>recv</i>()</i>, <i><i>recvfrom</i>()</i>, <i><i>recvmsg</i>()</i>, <i><i>send</i>()</i>, <i><i>sendmsg</i>()</i>, <i><i>sendto</i>()</i>, <i><i>setsockopt</i>()</i>, <i><i>shutdown</i>()</i>, <i><i>sockatmark</i>()</i>, <i><i>socket</i>()</i>, <i><i>socketpair</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
