---
title: "probe::stapio.receive_control_message(3)"
name: "probe-stapio-receive_control_message"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-stapio-receive_control_message/"
description: "probe::stapio.receive_control_message – Received a control message"
---

<p>probe::stapio.receive_control_message – Received a control message</p> <h2>SYNOPSIS</h2>
<pre><code>stapio.receive_control_message </code></pre><h2>VALUES</h2>
<p><i>type</i></p>
<p>type of message being send; defined in runtime/transport/transport_msgs.h</p>
<p><i>len</i></p>
<p>the length (in bytes) of the data blob</p>
<p><i>data</i></p>
<p>a ptr to a binary blob of data sent as the control message</p> <h2>DESCRIPTION</h2>
<p>Fires just after a message was receieved and before it's processed.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::stap_staticmarkers</i>(3stap)</p>
