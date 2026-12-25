---
title: "zmq_has(3)"
name: "zmq_has"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_has/"
description: "zmq_has – check a ZMQ capability"
---

<p>zmq_has – check a ZMQ capability</p> <h2>SYNOPSIS</h2>
<pre><code>int zmq_has (const char *capability);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_has()</i> function shall report whether a specified capability is available in the library. This allows bindings and applications to probe a library directly, for transport and security options.</p>
<p>Capabilities shall be lowercase strings. The following capabilities are defined:</p>

<p>•ipc - the library supports the ipc:// protocol</p>

<p>•pgm - the library supports the pgm:// protocol</p>

<p>•tipc - the library supports the tipc:// protocol</p>

<p>•norm - the library supports the norm:// protocol</p>

<p>•curve - the library supports the CURVE security mechanism</p>

<p>•gssapi - the library supports the GSSAPI security mechanism</p>

<p>•draft - the library is built with the draft api</p>
<p>When this method is provided, the zmq.h header file will define ZMQ_HAS_CAPABILITIES.</p> <h2>RETURN VALUE</h2>
<p>The <i>zmq_has()</i> function shall return 1 if the specified capability is provided. Otherwise it shall return 0.</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>
