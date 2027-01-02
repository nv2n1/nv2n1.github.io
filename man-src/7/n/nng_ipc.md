---
title: "nng_ipc(7)"
name: "nng_ipc"
section: "7"
letter: "n"
url: "/docs/linux/man/7-nng_ipc/"
description: "nng_ipc – IPC transport"
---

<p>nng_ipc – IPC transport</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/transport/ipc/ipc.h&gt;
int nng_ipc_register(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>ipc</i> transport provides communication support between sockets within different processes on the same host. For POSIX platforms, this is implemented using UNIX domain sockets. For Windows, this is implemented using Windows Named Pipes. Other platforms may have different implementation strategies.</p> <h3>Registration</h3>
<p>This transport is generally built-in to the core, so no extra steps to use it should be necessary.</p> <h3>URI Formats</h3> <h3>Traditional Names</h3>
<p>This transport uses URIs using the scheme ipc://, followed by a path name in the file system where the socket or named pipe should be created.</p>

<p><br/>
<b>Tip</b></p><p>On Windows, all names are prefixed by \\.\pipe\ and do not <br/> reside in the normal file system. On POSIX platforms, the path is taken literally, and is relative to the current directory, unless it begins with /, in which case it is relative to the root directory.</p>
 
<p><br/>
<b>Note</b></p><p>When using relative paths on POSIX systems, the address used and returned <br/> in properties like NNG_OPT_LOCADDR and NNG_OPT_URL will also be relative. Consequently, they will only be interpreted the same by processes that have the same working directory. To ensure maximum portability and safety, absolute paths are recommended whenever possible.</p>
 
<p><br/>
<b>Note</b></p><p>If compatibility with legacy <i>nanomsg</i> applications is required, <br/> then path names must not be longer than 122 bytes, including the final NUL byte. This is because legacy versions of <i>nanomsg</i> cannot express URLs longer than 128 bytes, including the ipc:// prefix.</p>
 <h3>UNIX Aliases</h3>
<p>The unix:// scheme is an alias for ipc:// and can be used inter-changeably, but only on POSIX systems.</p>
<p>The purpose of this scheme is to support a future transport making use of AF_UNIX on Windows systems, at which time it will be necessary to discriminate between the Named Pipes and the AF_UNIX based transports.</p> <h3>Abstract Names</h3>
<p>On Linux, this transport also can support abstract sockets. Abstract sockets use a URI-encoded name after the scheme, which allows arbitrary values to be conveyed in the path, including embedded NUL bytes. For example, the name &quot;a\0b&quot; would be represented as abstract://a%00b.</p>

<p><br/>
<b>Tip</b></p><p>An empty name may be used with a listener to request “auto bind” be used to select a name. <br/> In this case the system will allocate a free name. The name assigned may be retrieved using NNG_OPT_LOCADDR.</p>
 
<p><br/>
<b>Note</b></p><p><i>NNG</i> cannot represent an abstract socket with the empty name.</p>
 
<p><br/>
<b>Note</b></p><p>Abstract names do not include the leading NUL byte used in the low-level socket address.</p>
 <p>Abstract sockets do not have any representation in the file system, and are automatically freed by the system when no longer in use. Abstract sockets ignore socket permissions, but it is still possible to determine the credentials of the peer with NNG_OPT_PEER_UID, etc.</p> <h3>Socket Address</h3>
<p>When using an nng_sockaddr structure, the actual structure is of type nng_sockaddr_ipc, except for abstract sockets, which use nng_sockaddr_abstract.</p> <h3>Transport Options</h3>
<p>The following transport options are supported by this transport, where supported by the underlying platform.</p>

<p>•NNG_OPT_IPC_PERMISSIONS</p>

<p>•NNG_OPT_IPC_SECURITY_DESCRIPTOR</p>

<p>•NNG_OPT_LOCADDR</p>

<p>•NNG_OPT_REMADDR</p>

<p>•NNG_OPT_PEER_GID</p>

<p>•NNG_OPT_PEER_PID</p>

<p>•NNG_OPT_PEER_UID</p>

<p>•NNG_OPT_PEER_ZONEID</p>

<p>•NNG_OPT_URL</p> <h2>SEE ALSO</h2>
<p>nng_sockaddr(5), nng_ipc_options(5), nng_options(5), nng(7)</p>
