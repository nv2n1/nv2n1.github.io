---
title: "zmonitor(3)"
name: "zmonitor"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmonitor/"
description: "zmonitor – Class for socket event monitor"
---

<p>zmonitor – Class for socket event monitor</p> <h2>SYNOPSIS</h2>
<pre><code>//  Create new zmonitor actor instance to monitor a zsock_t socket:
//
//      zactor_t *monitor = zactor_new (zmonitor, mysocket);
//
//  Destroy zmonitor instance.
//
//      zactor_destroy (&amp;monitor);
//
//  Enable verbose logging of commands and activity.
//
//      zstr_send (monitor, "VERBOSE");
//
//  Listen to monitor event type (zero or types, ending in NULL):
//      zstr_sendx (monitor, "LISTEN", type, ..., NULL);
//
//      Events:
//      CONNECTED
//      CONNECT_DELAYED
//      CONNECT_RETRIED
//      LISTENING
//      BIND_FAILED
//      ACCEPTED
//      ACCEPT_FAILED
//      CLOSED
//      CLOSE_FAILED
//      DISCONNECTED
//      MONITOR_STOPPED
//      ALL
//
//  Start monitor; after this, any further LISTEN commands are ignored.
//
//      zstr_send (monitor, "START");
//      zsock_wait (monitor);
//
//  Receive next monitor event:
//
//      zmsg_t *msg = zmsg_recv (monitor);
//
//  This is the zmonitor constructor as a zactor_fn; the argument can be
//  a zactor_t, zsock_t, or libzmq void * socket:
CZMQ_EXPORT void
    zmonitor (zsock_t *pipe, void *sock);
//  Selftest
CZMQ_EXPORT void
    zmonitor_test (bool verbose);
Please add '@interface' section in './../src/zmonitor.c'.</code></pre><h2>DESCRIPTION</h2>
<p>The zmonitor actor provides an API for obtaining socket events such as connected, listen, disconnected, etc. Socket events are only available for sockets connecting or bound to ipc:// and tcp:// endpoints.</p>
<p>This class wraps the ZMQ socket monitor API, see zmq_socket_monitor for details. Works on all versions of libzmq from 3.2 onwards. This class replaces zproxy_v2, and is meant for applications that use the CZMQ v3 API (meaning, zsock).</p> <h2>EXAMPLE</h2>
<p><b>From zmonitor_test method</b>.</p>
 <pre>zsock_t *client = zsock_new (ZMQ_DEALER);
assert (client);
zactor_t *clientmon = zactor_new (zmonitor, client);
assert (clientmon);
if (verbose)
    zstr_sendx (clientmon, &quot;VERBOSE&quot;, NULL);
zstr_sendx (clientmon, &quot;LISTEN&quot;, &quot;LISTENING&quot;, &quot;ACCEPTED&quot;, NULL);
#if defined (ZMQ_EVENT_HANDSHAKE_SUCCEED)
zstr_sendx (clientmon, &quot;LISTEN&quot;, &quot;HANDSHAKE_SUCCEED&quot;, NULL);
#endif
#if defined (ZMQ_EVENT_HANDSHAKE_SUCCEEDED)
zstr_sendx (clientmon, &quot;LISTEN&quot;, &quot;HANDSHAKE_SUCCEEDED&quot;, NULL);
#endif
zstr_sendx (clientmon, &quot;START&quot;, NULL);
zsock_wait (clientmon);
zsock_t *server = zsock_new (ZMQ_DEALER);
assert (server);
zactor_t *servermon = zactor_new (zmonitor, server);
assert (servermon);
if (verbose)
    zstr_sendx (servermon, &quot;VERBOSE&quot;, NULL);
zstr_sendx (servermon, &quot;LISTEN&quot;, &quot;CONNECTED&quot;, &quot;DISCONNECTED&quot;, NULL);
zstr_sendx (servermon, &quot;START&quot;, NULL);
zsock_wait (servermon);
//  Allow a brief time for the message to get there...
zmq_poll (NULL, 0, 200);
//  Check client is now listening
int port_nbr = zsock_bind (client, &quot;tcp://127.0.0.1:*&quot;);
assert (port_nbr != -1);
s_assert_event (clientmon, &quot;LISTENING&quot;);
//  Check server connected to client
zsock_connect (server, &quot;tcp://127.0.0.1:%d&quot;, port_nbr);
s_assert_event (servermon, &quot;CONNECTED&quot;);
//  Check client accepted connection
s_assert_event (clientmon, &quot;ACCEPTED&quot;);
#if defined (ZMQ_EVENT_HANDSHAKE_SUCCEED)
s_assert_event (clientmon, &quot;HANDSHAKE_SUCCEED&quot;);
#endif
#if defined (ZMQ_EVENT_HANDSHAKE_SUCCEEDED)
s_assert_event (clientmon, &quot;HANDSHAKE_SUCCEEDED&quot;);
#endif
zactor_destroy (&amp;clientmon);
zactor_destroy (&amp;servermon);
zsock_destroy (&amp;client);
zsock_destroy (&amp;server);
#if defined (__WINDOWS__)
zsys_shutdown();
#endif</pre>  <h2>AUTHORS</h2>
<p>The czmq manual was written by the authors in the AUTHORS file.</p> <h2>RESOURCES</h2>
<p>Main web site: <b></b></p>
<p>Report bugs to the email &lt;<b>zeromq-dev@lists.zeromq.org</b>[1]&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) the Contributors as noted in the AUTHORS file. This file is part of CZMQ, the high-level C binding for 0MQ: http://czmq.zeromq.org. This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0. If a copy of the MPL was not distributed with this file, You can obtain one at http://mozilla.org/MPL/2.0/. LICENSE included with the czmq distribution.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>zeromq-dev@lists.zeromq.org</dd>
</dl>
<p>mailto:zeromq-dev@lists.zeromq.org</p>
