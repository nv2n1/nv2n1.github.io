---
title: "Net::Write(3)"
name: "net-write"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-write/"
description: "Net::Write – a portable interface to open and send raw data to network"
---

<p>Net::Write – a portable interface to open and send raw data to network</p> <h2>DESCRIPTION</h2>
<p><b>Net::Write</b> provides a portable interface to open a network interface, and be able to write raw data directly to the network. It juste provides three methods when a <b>Net::Write</b> object has been created for an interface: <b>open</b>, <b>send</b>, <b>close</b>.</p>
<p>It is possible to open a network interface to send frames at layer 2 (you craft a frame from link layer), or at layer 3 (you craft a frame from network layer), or at layer 4 (you craft a frame from transport layer).</p>
<p>NOTE: not all operating systems support all layer opening. Currently, Windows only supports opening and sending at layer 2. Other Unix systems should be able to open and send at all layers.</p> <h2>SEE ALSO</h2>
<p>Net::Write::Layer, Net::Write::Layer2, Net::Write::Layer3, Net::Write::Layer4</p> <h2>AUTHOR</h2>
<p>Patrice &lt;GomoR&gt; Auffret</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2006-2015, Patrice &lt;GomoR&gt; Auffret</p>
<p>You may distribute this module under the terms of the Artistic license. See LICENSE.Artistic file in the source distribution archive.</p>
