---
title: "unix(4)"
name: "unix"
section: "4"
letter: "u"
url: "/docs/linux/man/4-unix/"
description: "unix – UNIX-domain protocol family"
---

<p><code>unix</code> – UNIX-domain protocol family</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/un.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The UNIX-domain protocol family is a collection of protocols that provides local (on-machine) interprocess communication through the normal <a href="/docs/linux/man/2-socket/">socket</a>(2) mechanisms. The UNIX-domain family supports the <code>SOCK_STREAM</code>, <code>SOCK_SEQPACKET</code>, and <code>SOCK_DGRAM</code> socket types and uses file system pathnames for addressing.</p> <h2>ADDRESSING</h2>
<p>UNIX-domain addresses are variable-length file system pathnames of at most 104 characters. The include file <code>&lt;sys/un.h&gt;</code> defines this address:</p> <pre>struct sockaddr_un {
	u_char	sun_len;
	u_char	sun_family;
	char	sun_path[104];
};</pre> <p>Binding a name to a UNIX-domain socket with <a href="/docs/linux/man/2-bind/">bind</a>(2) causes a socket file to be created in the file system. This file is <i>not</i> removed when the socket is closed — <a href="/docs/linux/man/2-unlink/">unlink</a>(2) must be used to remove the file.</p>
<p>The length of UNIX-domain address, required by <a href="/docs/linux/man/2-bind/">bind</a>(2) and <a href="/docs/linux/man/2-connect/">connect</a>(2), can be calculated by the macro <code>SUN_LEN</code>() defined in <code>&lt;sys/un.h&gt;</code>. The <var>sun_path</var> field must be terminated by a <code>NUL</code> character to be used with <code>SUN_LEN</code>(), but the terminating <code>NUL</code> is <i>not</i> part of the address.</p>
<p>The UNIX-domain protocol family does not support broadcast addressing or any form of “wildcard” matching on incoming messages. All addresses are absolute- or relative-pathnames of other UNIX-domain sockets. Normal file system access-control mechanisms are also applied when referencing pathnames; e.g., the destination of a <a href="/docs/linux/man/2-connect/">connect</a>(2) or <a href="/docs/linux/man/2-sendto/">sendto</a>(2) must be writable.</p> <h2>CONTROL MESSAGES</h2>
<p>The UNIX-domain sockets support the communication of UNIX file descriptors and process credentials through the use of the <var>msg_control</var> field in the <var>msg</var> argument to <a href="/docs/linux/man/2-sendmsg/">sendmsg</a>(2) and <a href="/docs/linux/man/2-recvmsg/">recvmsg</a>(2). The items to be passed are described using a <var>struct cmsghdr</var> that is defined in the include file <code>&lt;sys/socket.h&gt;</code>.</p>
<p>To send file descriptors, the type of the message is <code>SCM_RIGHTS</code>, and the data portion of the messages is an array of integers representing the file descriptors to be passed. The number of descriptors being passed is defined by the length field of the message; the length field is the sum of the size of the header plus the size of the array of file descriptors.</p>
<p>The received descriptor is a <i>duplicate</i> of the sender's descriptor, as if it were created via <code>dup(fd)</code> or <code>fcntl(fd, F_DUPFD_CLOEXEC, 0)</code> depending on whether <code>MSG_CMSG_CLOEXEC</code> is passed in the <a href="/docs/linux/man/2-recvmsg/">recvmsg</a>(2) call. Descriptors that are awaiting delivery, or that are purposely not received, are automatically closed by the system when the destination socket is closed.</p>
<p>Credentials of the sending process can be transmitted explicitly using a control message of type <code>SCM_CREDS</code> with a data portion of type <var>struct cmsgcred</var>, defined in <code>&lt;sys/socket.h&gt;</code> as follows:</p> <pre>struct cmsgcred {
  pid_t	cmcred_pid;		/* PID of sending process */
  uid_t	cmcred_uid;		/* real UID of sending process */
  uid_t	cmcred_euid;		/* effective UID of sending process */
  gid_t	cmcred_gid;		/* real GID of sending process */
  short	cmcred_ngroups;		/* number of groups */
  gid_t	cmcred_groups[CMGROUP_MAX];	/* groups */
};</pre> <p>The sender should pass a zeroed buffer which will be filled in by the system.</p>
<p>The group list is truncated to at most <code>CMGROUP_MAX</code> GIDs.</p>
<p>The process ID <var>cmcred_pid</var> should not be looked up (such as via the <code>KERN_PROC_PID</code> sysctl) for making security decisions. The sending process could have exited and its process ID already been reused for a new process.</p> <h2>SOCKET OPTIONS</h2>
<p>UNIX domain sockets support a number of socket options for the options level <code>SOL_LOCAL</code>, which can be set with <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2) and tested with <a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2):</p>
<dl> 
<dt><code>LOCAL_CREDS</code></dt> 
<dd>This option may be enabled on <code>SOCK_DGRAM</code>, <code>SOCK_SEQPACKET</code>, or a <code>SOCK_STREAM</code> socket. This option provides a mechanism for the receiver to receive the credentials of the process calling <a href="/docs/linux/man/2-write/">write</a>(2), <a href="/docs/linux/man/2-send/">send</a>(2), <a href="/docs/linux/man/2-sendto/">sendto</a>(2) or <a href="/docs/linux/man/2-sendmsg/">sendmsg</a>(2) as a <a href="/docs/linux/man/2-recvmsg/">recvmsg</a>(2) control message. The <var>msg_control</var> field in the <var>msghdr</var> structure points to a buffer that contains a <var>cmsghdr</var> structure followed by a variable length <var>sockcred</var> structure, defined in <code>&lt;sys/socket.h&gt;</code> as follows: <pre>struct sockcred {
  uid_t	sc_uid;		/* real user id */
  uid_t	sc_euid;	/* effective user id */
  gid_t	sc_gid;		/* real group id */
  gid_t	sc_egid;	/* effective group id */
  int	sc_ngroups;	/* number of supplemental groups */
  gid_t	sc_groups[1];	/* variable length */
};</pre> <p>The current implementation truncates the group list to at most <code>CMGROUP_MAX</code> groups.</p> <p>The <code>SOCKCREDSIZE</code>() macro computes the size of the <var>sockcred</var> structure for a specified number of groups. The <var>cmsghdr</var> fields have the following values:</p> <pre>cmsg_len = CMSG_LEN(SOCKCREDSIZE(ngroups))
cmsg_level = SOL_SOCKET
cmsg_type = SCM_CREDS</pre> <p>On <code>SOCK_STREAM</code> and <code>SOCK_SEQPACKET</code> sockets credentials are passed only on the first read from a socket, then the system clears the option on the socket.</p> <p>This option and the above explicit <var>struct cmsgcred</var> both use the same value <code>SCM_CREDS</code> but incompatible control messages. If this option is enabled and the sender attached a <code>SCM_CREDS</code> control message with a <var>struct cmsgcred</var>, it will be discarded and a <var>struct sockcred</var> will be included.</p> <p>Many setuid programs will <a href="/docs/linux/man/2-write/">write</a>(2) data at least partially controlled by the invoker, such as error messages. Therefore, a message accompanied by a particular <var>sc_euid</var> value should not be trusted as being from that user.</p> </dd> 
<dt><code>LOCAL_CONNWAIT</code></dt> 
<dd>Used with <code>SOCK_STREAM</code> sockets, this option causes the <a href="/docs/linux/man/2-connect/">connect</a>(2) function to block until <a href="/docs/linux/man/2-accept/">accept</a>(2) has been called on the listening socket.</dd> 
<dt><code>LOCAL_PEERCRED</code></dt> 
<dd>Requested via <a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2) on a <code>SOCK_STREAM</code> socket returns credentials of the remote side. These will arrive in the form of a filled in <var>xucred</var> structure, defined in <code>&lt;sys/ucred.h&gt;</code> as follows: <pre>struct xucred {
  u_int	cr_version;		/* structure layout version */
  uid_t	cr_uid;			/* effective user id */
  short	cr_ngroups;		/* number of groups */
  gid_t	cr_groups[XU_NGROUPS];	/* groups */
};</pre> The <var>cr_version</var> fields should be checked against <code>XUCRED_VERSION</code> define. <p>The credentials presented to the server (the <a href="/docs/linux/man/2-listen/">listen</a>(2) caller) are those of the client when it called <a href="/docs/linux/man/2-connect/">connect</a>(2); the credentials presented to the client (the <a href="/docs/linux/man/2-connect/">connect</a>(2) caller) are those of the server when it called <a href="/docs/linux/man/2-listen/">listen</a>(2). This mechanism is reliable; there is no way for either party to influence the credentials presented to its peer except by calling the appropriate system call (e.g., <a href="/docs/linux/man/2-connect/">connect</a>(2) or <a href="/docs/linux/man/2-listen/">listen</a>(2)) under different effective credentials.</p> <p>To reliably obtain peer credentials on a <code>SOCK_DGRAM</code> socket refer to the <code>LOCAL_CREDS</code> socket option.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-connect/">connect</a>(2), <a href="/docs/linux/man/2-dup/">dup</a>(2), <a href="/docs/linux/man/2-fcntl/">fcntl</a>(2), <a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2), <a href="/docs/linux/man/2-listen/">listen</a>(2), <a href="/docs/linux/man/2-recvmsg/">recvmsg</a>(2), <a href="/docs/linux/man/2-sendto/">sendto</a>(2), <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2), <a href="/docs/linux/man/2-socket/">socket</a>(2), <a href="/docs/linux/man/3-cmsg_data/">CMSG_DATA</a>(3), <a href="/docs/linux/man/4-intro/">intro</a>(4)</p>
<p><cite>An Introductory 4.3 BSD Interprocess Communication Tutorial, <i>PS1</i>, 7.</cite></p>
<p><cite>An Advanced 4.3 BSD Interprocess Communication Tutorial, <i>PS1</i>, 8.</cite></p>
