---
title: "srp_daemon.service(5)"
name: "srp_daemon-service"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srp_daemon-service/"
description: "srp_daemon.service – srp_daemon systemd service that controls all ports"
---

<p>srp_daemon.service – srp_daemon systemd service that controls all ports</p> <h2>SYNOPSIS</h2>
<pre><code>srp_daemon.service</code></pre><h2>DESCRIPTION</h2>
<p>The srp_daemon.service controls whether or not any srp_daemon processes are running. Although no srp_daemon processes are controlled directly by the srp_daemon.service, this service controls whether or not any srp_daemon_port@.service are allowed to be active. Each srp_daemon_port@.service controls one srp_daemon process.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-srp_daemon/">srp_daemon</a></b>(1), <b>srp_daemon_port@.service</b>(5), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1)</p>
