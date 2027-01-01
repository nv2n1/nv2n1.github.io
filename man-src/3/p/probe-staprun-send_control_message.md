---
title: "probe::staprun.send_control_message(3)"
name: "probe-staprun-send_control_message"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-staprun-send_control_message/"
description: "probe::staprun.send_control_message – Sending a control message"
---

<p>probe::staprun.send_control_message – Sending a control message</p> <h2>SYNOPSIS</h2>
<pre><code>staprun.send_control_message </code></pre><h2>VALUES</h2>
<p><i>len</i></p>
<p>the length (in bytes) of the data blob</p>
<p><i>data</i></p>
<p>a ptr to a binary blob of data sent as the control message</p>
<p><i>type</i></p>
<p>type of message being send; defined in runtime/transport/transport_msgs.h</p> <h2>DESCRIPTION</h2>
<p>Fires at the beginning of the send_request function.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::stap_staticmarkers</i>(3stap)</p>
