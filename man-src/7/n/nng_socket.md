---
title: "nng_socket(7)"
name: "nng_socket"
section: "7"
letter: "n"
url: "/docs/linux/man/7-nng_socket/"
description: "nng_socket – BSD Socket transport (experimental)"
---

<p>nng_socket – BSD Socket transport (experimental)</p> <h2>DESCRIPTION</h2>
<p>The <i>socket</i> transport supports communication between peers across arbitrary BSD sockets, such as those that are created with nng_socket_pair().</p>
<p>This transport only supports listeners, using nng_listener_create().</p>

<p><br/>
<b>Note</b></p><p>Attempts to create dialers using this transport will result in NNG_ENOTSUP.</p>
 <p>The socket file descriptor is passed to the listener using the NNG_OPT_SOCKET_FD option (as an integer). Setting this option will cause the listener to create a pipe associated backed by the file descriptor.</p>
<p>The protocol between peers using this transport is compatible with the protocol used for the TCP transport, but this is an implementation detail and subject to change without notice.</p>

<p><br/>
<b>Note</b></p><p>This transport is <b>experimental</b>, and at present is only supported on POSIX platforms.</p>
 <h3>Registration</h3>
<p>No special action is necessary to register this transport.</p> <h3>URI Format</h3>
<p>This transport uses the URL socket://, without further qualification.</p> <h3>Socket Address</h3>
<p>The socket address will be of family NNG_AF_UNSPEC. There are no further socket details available.</p> <h3>Transport Options</h3>
<p>The following transport option is available:</p>
<p>NNG_OPT_SOCKET_FD</p>
<p>(int) This is a write-only option, that may be set multiple times on a listener. Each time this is set, the listener will create a pipe backed by the given file descriptor passed as an argument.</p>
<p>Additionally, the following options may be supported on pipes when the platform supports them:</p>

<p>•NNG_OPT_PEER_GID</p>

<p>•NNG_OPT_PEER_PID</p>

<p>•NNG_OPT_PEER_UID</p>

<p>•NNG_OPT_PEER_ZONEID</p> <h2>SEE ALSO</h2>
<p>nng_socket_pair(3), nng_dialer(5), nng_listener(5), nng_options(5), nng_pipe(5), nng_sockaddr(5), nng(7)</p>
