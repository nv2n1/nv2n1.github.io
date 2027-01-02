---
title: "nng_ipc_options(5)"
name: "nng_ipc_options"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nng_ipc_options/"
description: "nng_ipc_options – IPC-specific options"
---

<p>nng_ipc_options – IPC-specific options</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
#define NNG_OPT_IPC_PEER_GID            "ipc:peer-gid"
#define NNG_OPT_IPC_PEER_PID            "ipc:peer-pid"
#define NNG_OPT_IPC_PEER_UID            "ipc:peer-uid"
#define NNG_OPT_IPC_PEER_ZONEID         "ipc:peer-zoneid"
#define NNG_OPT_IPC_PERMISSIONS         "ipc:permissions"
#define NNG_OPT_IPC_SECURITY_DESCRIPTOR "ipc:security-descriptor"</code></pre><h2>DESCRIPTION</h2>
<p>This page documents the various standard options that can be set or retrieved on objects using IPC.</p>
<p>The option names should always be used by their symbolic definitions.</p>
<p>In the following list of options, the name of the option is supplied, along with the data type of the underlying value.</p>
<p>Some options are only meaningful or supported in certain contexts, or may have other access restrictions. An attempt has been made to include details about such restrictions in the description of the option.</p>

<p><br/>
<b>Note</b></p><p>The availability of the following options is platform-specific, <br/> as the implementations of IPC are quite different on Windows and POSIX systems.</p>
 <p>NNG_OPT_IPC_PERMISSIONS</p>
<p>(int) This write-only option may be applied to a listener to configure the permissions that are used on the UNIX domain socket created by that listener. This property is only supported on POSIX systems. The value is of type int, representing the normal permission bits on a file, such as 0600 (typically meaning read-write to the owner, and no permissions for anyone else.) The default is system-specific, most often 0644.</p>
<p><br/>
<b>Important</b></p><p>Not all systems validate these permissions. <br/> In particular, illumos and Solaris are known to ignore these permission settings when connecting.</p>
 
<p><br/>
<b>Note</b></p><p>Normally both read and write permission will be necessary for a <br/> peer dialer to connect. See your system documentation for UNIX domain sockets for more information.</p>
 
<p><br/>
<b>Note</b></p><p>The <i>umask</i> of the process is <b>not</b> applied to these bits.</p>
 
<p><br/>
<b>Tip</b></p><p>The best practice for limiting access is to place the socket in a <br/> directory writable only by the server, and only readable and searchable by clients. All mainstream POSIX systems will fail to permit a client to connect to a socket located in a directory for which the client lacks search (execute) permission.</p>
 <p>NNG_OPT_IPC_SECURITY_DESCRIPTOR</p>
<p>(PSECURITY_DESCRIPTOR) This write-only option may be used on listeners on Windows platforms to configure the SECURITY_DESCRIPTOR that is used when creating the underlying named pipe. The value is a pointer, PSECURITY_DESCRIPTOR, and may only be applied to listeners that have not been started yet.</p> <h3>Common Platform Specific Options</h3>
<p>The following options are supported by this transport when the underlying platform supports them:</p>

<p>•NNG_OPT_PEER_GID (also available as NNG_OPT_IPC_PEER_GID)</p>

<p>•NNG_OPT_PEER_PID (also available as NNG_OPT_IPC_PEER_PID)</p>

<p>•NNG_OPT_PEER_UID (also available as NNG_OPT_IPC_PEER_UID)</p>

<p>•NNG_OPT_PEER_ZONEID (also available as NNG_OPT_IPC_PEER_ZONEID)</p> <h3>Inherited Options</h3>
<p>Generally, the following option values are also available when appropriate for the context:</p>

<p>•NNG_OPT_LOCADDR</p>

<p>•NNG_OPT_REMADDR</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-nng_dialer_get/">nng_dialer_get</a>(3), <a href="/docs/linux/man/3-nng_dialer_set/">nng_dialer_set</a>(3), <a href="/docs/linux/man/3-nng_listener_get/">nng_listener_get</a>(3), <a href="/docs/linux/man/3-nng_listener_set/">nng_listener_set</a>(3), <a href="/docs/linux/man/3-nng_pipe_get/">nng_pipe_get</a>(3), nng_options(5) nng(7), nng_ipc(7)</p>
