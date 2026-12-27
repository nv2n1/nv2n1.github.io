---
title: "sd_varlink_server_new(3)"
name: "sd_varlink_server_new"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_varlink_server_new/"
description: "sd_varlink_server_new – Allocate Varlink server object"
---

<p>sd_varlink_server_new – Allocate Varlink server object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-varlink.h&gt;
int sd_varlink_server_new(sd_varlink_server** ret, sd_varlink_server_flags_t flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_varlink_server_new()</b> allocates a new Varlink server object. Initially the server does not listen on any socket or file descriptor. The newly allocated server object is returned in the <i>ret</i> parameter. Use <b>sd_varlink_server_unref()</b> to release the server object again after use.</p>
<p>The following flags may be passed in the <i>flags</i> parameter:</p>

<p>•<b>SD_VARLINK_SERVER_ROOT_ONLY</b>: only allow connections from UID 0 (i.e. the root user). This has two effects: any incoming connections is authenticated via <b>SO_PEERCRED</b> ensuring the UID reported by the kernel is zero. If this check fails the connection is immediately terminated. Moreover, when binding a socket inode in the file system, the access mode is set to 0600 (rather than 0666). If this option is used connections on non-<b>AF_UNIX</b> sockets or via pipes are never permitted.</p>

<p>•<b>SD_VARLINK_SERVER_MYSELF_ONLY</b>: this is very similar to <b>SD_VARLINK_SERVER_ROOT_ONLY</b> but enforces that the connecting client's UID must match the server's UID (i.e. the UID this function is invoked as). For servers that run as UID 0 the flags are equivalent. If both flags are specified in combination, connections are allowed by both UID 0 and the server's own UID.</p>

<p>•<b>SD_VARLINK_SERVER_ACCOUNT_UID</b>: if set connection accounting per client UID is enabled, and a limit on concurrent connections from the same UID is enforced. The limit can be set via <b>sd_varlink_server_set_connections_per_uid_max()</b>, and defaults to 3/4th of the total concurrent connection limit, as settable via <b>sd_varlink_server_set_connections_max()</b>.</p>

<p>•<b>SD_VARLINK_SERVER_INHERIT_USERDATA</b>: if set the user data field for incoming connection (i.e. <b>sd_varlink</b>) objects (as settable via <b>sd_varlink_set_userdata()</b>) is automatically set to the userdata field of the server (i.e. <b>sd_varlink_server</b>) object (as settable via <b>sd_varlink_server_set_userdata()</b>). If this flag is not specified the connection's user data field will default to <b>NULL</b>.</p>

<p>•<b>SD_VARLINK_SERVER_INPUT_SENSITIVE</b>: mark all incoming method call parameters as security sensitive (equivalent to calling <b>sd_json_variant_sensitive()</b>). This is useful for services that deal with secrets and similar, as it ensures that the parameters are kept out of debug logging, and memory used by the parameters is erased after use.</p>

<p>•<b>SD_VARLINK_SERVER_ALLOW_FD_PASSING_INPUT</b>: if set, allow receiving UNIX file descriptors via the connections, equivalent to calling <b>sd_varlink_set_allow_fd_passing_input()</b> immediately for each incoming connection. Note that this only has an effect if <b>AF_UNIX</b> sockets are used for communication.</p>

<p>•<b>SD_VARLINK_SERVER_ALLOW_FD_PASSING_OUTPUT</b>: similar, but controls sending of UNIX file descriptors.</p>

<p>•<b>SD_VARLINK_SERVER_FD_PASSING_INPUT_STRICT</b>: this flag can be used in conjunction with <b>SD_VARLINK_SERVER_ALLOW_FD_PASSING_INPUT</b>. If so, file descriptor passing is turned off on the listening sockets already, ensuring that the connection sockets derived from it at no time have file descriptor passing enabled. If <b>SD_VARLINK_SERVER_ALLOW_FD_PASSING_INPUT</b> is used without <b>SD_VARLINK_SERVER_FD_PASSING_INPUT_STRICT</b> then a choice when to prohibit or allow file descriptor passing can still be made after the connection came in, however permitting a time window where file descriptors might already be enqueued, that then need to be dropped again.</p>

<p>•<b>SD_VARLINK_SERVER_HANDLE_SIGINT</b>: if set, and <b>sd_varlink_server_loop_auto()</b> is used, incoming <b>SIGINT</b> process signals will be caught gracefully and cause the event loop to exit cleanly.</p>

<p>•<b>SD_VARLINK_SERVER_HANDLE_SIGTERM</b>: similar, but does the same for <b>SIGTERM</b>.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_varlink_server_new()</b> returns a non-negative integer. On failure, it returns a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>An argument is invalid.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_varlink_server_new()</b> was added in version 257.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-varlink</b>(3)</p>
