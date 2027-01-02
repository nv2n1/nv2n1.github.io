---
title: "nng_sockaddr_ipc(5)"
name: "nng_sockaddr_ipc"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nng_sockaddr_ipc/"
description: "nng_sockaddr_ipc – IPC socket address"
---

<p>nng_sockaddr_ipc – IPC socket address</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
enum sockaddr_family {
    NNG_AF_IPC = 2,
};
typedef struct {
    uint16_t sa_family;
    char     sa_path[128];
} nng_sockaddr_ipc;</code></pre><h2>DESCRIPTION</h2><p> An nng_sockaddr_ipc is the flavor of nng_sockaddr used to represent addresses associated with IPC communication using the <i>ipc</i> transport.</p>
<p>The following structure members are present:</p>
<p>sa_family</p>
<p>This field will always have the value NNG_AF_IPC.</p>
<p>sa_path</p>
<p>This field holds the C string corresponding to path name where the IPC socket is located. For systems using UNIX domain sockets, this will be a path name in the file system, where the UNIX domain socket is located. For Windows systems, this is the path name of the Named Pipe, without the leading \\.pipe\ portion, which will be automatically added.</p>

<p><br/>
<b>Note</b></p><p>At this time, there is no support for abstract sockets.</p>
 
<p><br/>
<b>Tip</b></p><p>In order to ensure maximum compatibility, applications should avoid hard coding the size of the sa_path member explicitly, but use the <br/> sizeof operator to determine its actual size at compile time. Furthermore, the size is guaranteed to be at least 128, but paths of this length may not be supported on all systems.</p>
 
<p><br/>
<b>Tip</b></p><p>Portable applications should restrict themselves to path names of not more than 90 bytes. Most systems have <br/> limits around 100 bytes, but at least one system (HP-UX) is restricted to not more than 92 bytes including the NUL.</p>
 
<p><br/>
<b>Note</b></p><p>If compatibility with legacy <i>nanomsg</i> applications is required, then path names must not be longer than 122 bytes, including the final <br/> NUL byte. This is because legacy versions of <i>nanomsg</i> cannot express URLs longer than 128 bytes, including the ipc:// prefix.</p>
 <h2>SEE ALSO</h2>
<p>nng_sockaddr(5), nng_ipc(7) nng(7)</p>
