---
title: "fair(7)"
name: "fair"
section: "7"
letter: "f"
url: "/docs/linux/man/7-fair/"
description: "fair – simple TCP load balancing service"
---

<p><code>fair</code> – simple TCP load balancing service</p> <h2>DESCRIPTION</h2>
<p><code>fair</code> is a load balancer for TCP connections. It can be used to distribute incoming connections for SMTP, HTTP or any other TCP service to multiple hosts, distributing the load as evenly as possible.</p>
<p><code>fair</code> consists of two daemons. The <code>carrousel</code> is the front-end; it keeps track of back-end hosts and their status, and forwards incoming connections to the back-ends in such a way that the load is distributed fairly. The <code>transponder</code> runs on the back-end hosts, it registers with the carrousel and sends it status information. The TCP connections forwarded by the <code>carrousel</code> are not sent to the <code>transponder</code> daemons but are sent directly to the desired service running on the back-end host. Both daemons share a single configuration file.</p> <h2>EXAMPLES</h2>
<p>The following example shows how to set up <code>fair</code> to service HTTP connections and to distribute them over back-ends in the 192.168.1.0/24 subnet.</p>
<p>The configuration file /etc/fair.conf contains the following:</p> <pre>WorkerService = http
BalancerService = http
AllowUDP = ^192.168.1.[0-9]+$</pre> <p>On www.example.com, the front-end server receiving the incoming HTTP connections, just run:</p> <pre>carrousel</pre> <p>On each of the back-ends run:</p> <pre>transponder www.example.com</pre> <h2>SEE ALSO</h2>
<p>carrousel(8), transponder(8), fair.conf(5)</p>
