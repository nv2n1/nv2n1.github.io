---
title: "zgossip(3)"
name: "zgossip"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zgossip/"
description: "zgossip – Class for decentralized configuration management"
---

<p>zgossip – Class for decentralized configuration management</p> <h2>SYNOPSIS</h2>
<pre><code>//  To work with zgossip, use the CZMQ zactor API:
//
//  Create new zgossip instance, passing logging prefix:
//
//      zactor_t *zgossip = zactor_new (zgossip, "myname");
//
//  Destroy zgossip instance
//
//      zactor_destroy (&amp;zgossip);
//
//  Enable verbose logging of commands and activity:
//
//      zstr_send (zgossip, "VERBOSE");
//
//  Bind zgossip to specified endpoint. TCP endpoints may specify
//  the port number as "*" to acquire an ephemeral port:
//
//      zstr_sendx (zgossip, "BIND", endpoint, NULL);
//
//  Return assigned port number, specifically when BIND was done using an
//  an ephemeral port:
//
//      zstr_sendx (zgossip, "PORT", NULL);
//      char *command, *port_str;
//      zstr_recvx (zgossip, &amp;command, &amp;port_str, NULL);
//      assert (streq (command, "PORT"));
//
//  Specify configuration file to load, overwriting any previous loaded
//  configuration file or options:
//
//      zstr_sendx (zgossip, "LOAD", filename, NULL);
//
//  Set configuration path value:
//
//      zstr_sendx (zgossip, "SET", path, value, NULL);
//
//  Save configuration data to config file on disk:
//
//      zstr_sendx (zgossip, "SAVE", filename, NULL);
//
//  Send zmsg_t instance to zgossip:
//
//      zactor_send (zgossip, &amp;msg);
//
//  Receive zmsg_t instance from zgossip:
//
//      zmsg_t *msg = zactor_recv (zgossip);
//
//  This is the zgossip constructor as a zactor_fn:
//
CZMQ_EXPORT void
    zgossip (zsock_t *pipe, void *args);
//  Self test of this class
CZMQ_EXPORT void
    zgossip_test (bool verbose);
Please add '@interface' section in './../src/zgossip.c'.</code></pre><h2>DESCRIPTION</h2>
<p>Implements a gossip protocol for decentralized configuration management. Your applications nodes form a loosely connected network (which can have cycles), and publish name/value tuples. Each node re-distributes the new tuples it receives, so that the entire network eventually achieves a consistent state. The current design does not expire tuples.</p>
<p>Provides these commands (sent as multipart strings to the actor):</p>

<p>•BIND endpoint — binds the gossip service to specified endpoint</p>

<p>•PORT — returns the last TCP port, if any, used for binding</p>

<p>•LOAD configfile — load configuration from specified file</p>

<p>•SET configpath value — set configuration path = value</p>

<p>•SAVE configfile — save configuration to specified file</p>

<p>•CONNECT endpoint — connect the gossip service to the specified peer</p>

<p>•PUBLISH key value — publish a key/value pair to the gossip cluster</p>

<p>•STATUS — return number of key/value pairs held by gossip service</p>

<p>•ZAP DOMAIN domain — set the ZAP DOMAIN domain = value</p>
<p>Returns these messages:</p>

<p>•PORT number — reply to PORT command</p>

<p>•STATUS number — reply to STATUS command</p>

<p>•DELIVER key value — new tuple delivered from network</p>
<p>The gossip protocol distributes information around a loosely-connected network of gossip services. The information consists of name/value pairs published by applications at any point in the network. The goal of the gossip protocol is to create eventual consistency between all the using applications.</p>
<p>The name/value pairs (tuples) can be used for configuration data, for status updates, for presence, or for discovery. When used for discovery, the gossip protocol works as an alternative to e.g. UDP beaconing.</p>
<p>The gossip network consists of a set of loosely-coupled nodes that exchange tuples. Nodes can be connected across arbitrary transports, so the gossip network can have nodes that communicate over inproc, over IPC, and/or over TCP, at the same time.</p>
<p>Each node runs the same stack, which is a server-client hybrid using a modified Harmony pattern (from Chapter 8 of the Guide): <b>http://zguide.zeromq.org/page:all#True-Peer-Connectivity-Harmony-Pattern</b></p>
<p>Each node provides a ROUTER socket that accepts client connections on an key defined by the application via a BIND command. The state machine for these connections is in zgossip.xml, and the generated code is in zgossip_engine.inc.</p>
<p>Each node additionally creates outbound connections via DEALER sockets to a set of servers (&quot;remotes&quot;), and under control of the calling app, which sends CONNECT commands for each configured remote.</p>
<p>The messages between client and server are defined in zgossip_msg.xml. We built this stack using the zeromq/zproto toolkit.</p>
<p>To join the gossip network, a node connects to one or more peers. Each peer acts as a forwarder. This loosely-coupled network can scale to thousands of nodes. However the gossip protocol is NOT designed to be efficient, and should not be used for application data, as the same tuples may be sent many times across the network.</p>
<p>The basic logic of the gossip service is to accept PUBLISH messages from its owning application, and to forward these to every remote, and every client it talks to. When a node gets a duplicate tuple, it throws it away. When a node gets a new tuple, it stores it, and forwards it as just described.</p>
<p>At present there is no way to expire tuples from the network.</p>
<p>The assumptions in this design are:</p>

<p>•The data set is slow-changing. Thus, the cost of the gossip protocol is irrelevant with respect to other traffic.</p> <h2>EXAMPLE</h2>
<p><b>From zgossip_test method</b>.</p>
 <pre>//  Test basic client-to-server operation of the protocol
zactor_t *server = zactor_new (zgossip, &quot;server&quot;);
assert (server);
if (verbose)
    zstr_send (server, &quot;VERBOSE&quot;);
zstr_sendx (server, &quot;BIND&quot;, &quot;inproc://zgossip&quot;, NULL);
zsock_t *client = zsock_new (ZMQ_DEALER);
assert (client);
zsock_set_rcvtimeo (client, 2000);
int rc = zsock_connect (client, &quot;inproc://zgossip&quot;);
assert (rc == 0);
//  Send HELLO, which gets no message
zgossip_msg_t *message = zgossip_msg_new ();
zgossip_msg_set_id (message, ZGOSSIP_MSG_HELLO);
zgossip_msg_send (message, client);
//  Send PING, expect PONG back
zgossip_msg_set_id (message, ZGOSSIP_MSG_PING);
zgossip_msg_send (message, client);
zgossip_msg_recv (message, client);
assert (zgossip_msg_id (message) == ZGOSSIP_MSG_PONG);
zgossip_msg_destroy (&amp;message);
zactor_destroy (&amp;server);
zsock_destroy (&amp;client);
//  Test peer-to-peer operations
zactor_t *base = zactor_new (zgossip, &quot;base&quot;);
assert (base);
if (verbose)
    zstr_send (base, &quot;VERBOSE&quot;);
//  Set a 100msec timeout on clients so we can test expiry
zstr_sendx (base, &quot;SET&quot;, &quot;server/timeout&quot;, &quot;100&quot;, NULL);
zstr_sendx (base, &quot;BIND&quot;, &quot;inproc://base&quot;, NULL);
zactor_t *alpha = zactor_new (zgossip, &quot;alpha&quot;);
assert (alpha);
if (verbose)
    zstr_send (alpha, &quot;VERBOSE&quot;);
zstr_sendx (alpha, &quot;CONNECT&quot;, &quot;inproc://base&quot;, NULL);
zstr_sendx (alpha, &quot;PUBLISH&quot;, &quot;inproc://alpha-1&quot;, &quot;service1&quot;, NULL);
zstr_sendx (alpha, &quot;PUBLISH&quot;, &quot;inproc://alpha-2&quot;, &quot;service2&quot;, NULL);
zactor_t *beta = zactor_new (zgossip, &quot;beta&quot;);
assert (beta);
if (verbose)
    zstr_send (beta, &quot;VERBOSE&quot;);
zstr_sendx (beta, &quot;CONNECT&quot;, &quot;inproc://base&quot;, NULL);
zstr_sendx (beta, &quot;PUBLISH&quot;, &quot;inproc://beta-1&quot;, &quot;service1&quot;, NULL);
zstr_sendx (beta, &quot;PUBLISH&quot;, &quot;inproc://beta-2&quot;, &quot;service2&quot;, NULL);
//  got nothing
zclock_sleep (200);
zstr_send (alpha, &quot;STATUS&quot;);
char *command, *status, *key, *value;
zstr_recvx (alpha, &amp;command, &amp;key, &amp;value, NULL);
assert (streq (command, &quot;DELIVER&quot;));
assert (streq (key, &quot;inproc://alpha-1&quot;));
assert (streq (value, &quot;service1&quot;));
zstr_free (&amp;command);
zstr_free (&amp;key);
zstr_free (&amp;value);
zstr_recvx (alpha, &amp;command, &amp;key, &amp;value, NULL);
assert (streq (command, &quot;DELIVER&quot;));
assert (streq (key, &quot;inproc://alpha-2&quot;));
assert (streq (value, &quot;service2&quot;));
zstr_free (&amp;command);
zstr_free (&amp;key);
zstr_free (&amp;value);
zstr_recvx (alpha, &amp;command, &amp;key, &amp;value, NULL);
assert (streq (command, &quot;DELIVER&quot;));
assert (streq (key, &quot;inproc://beta-1&quot;));
assert (streq (value, &quot;service1&quot;));
zstr_free (&amp;command);
zstr_free (&amp;key);
zstr_free (&amp;value);
zstr_recvx (alpha, &amp;command, &amp;key, &amp;value, NULL);
assert (streq (command, &quot;DELIVER&quot;));
assert (streq (key, &quot;inproc://beta-2&quot;));
assert (streq (value, &quot;service2&quot;));
zstr_free (&amp;command);
zstr_free (&amp;key);
zstr_free (&amp;value);
zstr_recvx (alpha, &amp;command, &amp;status, NULL);
assert (streq (command, &quot;STATUS&quot;));
assert (atoi (status) == 4);
zstr_free (&amp;command);
zstr_free (&amp;status);
zactor_destroy (&amp;base);
zactor_destroy (&amp;alpha);
zactor_destroy (&amp;beta);
#ifdef CZMQ_BUILD_DRAFT_API
//  DRAFT-API: Security
// curve
if (zsys_has_curve()) {
    if (verbose)
        printf(&quot;testing CURVE support&quot;);
    zclock_sleep (2000);
    zactor_t *auth = zactor_new(zauth, NULL);
    assert (auth);
    if (verbose) {
        zstr_sendx (auth, &quot;VERBOSE&quot;, NULL);
        zsock_wait (auth);
    }
    zstr_sendx(auth,&quot;ALLOW&quot;,&quot;127.0.0.1&quot;,NULL);
    zsock_wait(auth);
    zstr_sendx (auth, &quot;CURVE&quot;, CURVE_ALLOW_ANY, NULL);
    zsock_wait (auth);
    server = zactor_new (zgossip, &quot;server&quot;);
    if (verbose)
        zstr_send (server, &quot;VERBOSE&quot;);
    assert (server);
    zcert_t *client1_cert = zcert_new ();
    zcert_t *server_cert = zcert_new ();
    zstr_sendx (server, &quot;SET PUBLICKEY&quot;, zcert_public_txt (server_cert), NULL);
    zstr_sendx (server, &quot;SET SECRETKEY&quot;, zcert_secret_txt (server_cert), NULL);
    zstr_sendx (server, &quot;ZAP DOMAIN&quot;, &quot;TEST&quot;, NULL);
    zstr_sendx (server, &quot;BIND&quot;, &quot;tcp://127.0.0.1:*&quot;, NULL);
    zstr_sendx (server, &quot;PORT&quot;, NULL);
    zstr_recvx (server, &amp;command, &amp;value, NULL);
    assert (streq (command, &quot;PORT&quot;));
    int port = atoi (value);
    zstr_free (&amp;command);
    zstr_free (&amp;value);
    char endpoint [32];
    sprintf (endpoint, &quot;tcp://127.0.0.1:%d&quot;, port);
    zactor_t *client1 = zactor_new (zgossip, &quot;client&quot;);
    if (verbose)
        zstr_send (client1, &quot;VERBOSE&quot;);
    assert (client1);
    zstr_sendx (client1, &quot;SET PUBLICKEY&quot;, zcert_public_txt (client1_cert), NULL);
    zstr_sendx (client1, &quot;SET SECRETKEY&quot;, zcert_secret_txt (client1_cert), NULL);
    zstr_sendx (client1, &quot;ZAP DOMAIN&quot;, &quot;TEST&quot;, NULL);
    const char *public_txt = zcert_public_txt (server_cert);
    zstr_sendx (client1, &quot;CONNECT&quot;, endpoint, public_txt, NULL);
    zstr_sendx (client1, &quot;PUBLISH&quot;, &quot;tcp://127.0.0.1:9001&quot;, &quot;service1&quot;, NULL);
    zclock_sleep (500);
    zstr_send (server, &quot;STATUS&quot;);
    zclock_sleep (500);
    zstr_recvx (server, &amp;command, &amp;key, &amp;value, NULL);
    assert (streq (command, &quot;DELIVER&quot;));
    assert (streq (value, &quot;service1&quot;));
    zstr_free (&amp;command);
    zstr_free (&amp;key);
    zstr_free (&amp;value);
    zstr_sendx (client1, &quot;$TERM&quot;, NULL);
    zstr_sendx (server, &quot;$TERM&quot;, NULL);
    zclock_sleep(500);
    zcert_destroy (&amp;client1_cert);
    zcert_destroy (&amp;server_cert);
    zactor_destroy (&amp;client1);
    zactor_destroy (&amp;server);
    zactor_destroy (&amp;auth);
}
#endif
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
