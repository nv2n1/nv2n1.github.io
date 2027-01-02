---
title: "srp_daemon_port@.service(5)"
name: "srp_daemon_port-service"
section: "5"
letter: "s"
url: "/docs/linux/man/5-srp_daemon_port-service/"
description: "srp_daemon_port@.service – srp_daemon_port@ systemd service that controls a single port"
---

<p>srp_daemon_port@.service – srp_daemon_port@ systemd service that controls a single port</p> <h2>SYNOPSIS</h2>
<pre><code>srp_daemon_port@.service</code></pre><h2>DESCRIPTION</h2>
<p>The srp_daemon_port@.service controls whether or not an srp_daemon process is monitoring the RDMA port specified as template argument. The format for the RDMA port name is <i>dev:port</i> where <i>dev</i> is the name of an RDMA device and <i>port</i> is an port number starting from one. Starting an instance of this template will start an srp_daemon process. Stopping an instance of this template will stop the srp_daemon process for the specified port. It can be prevented that srp_daemon is started for a certain port by masking the corresponding systemd service, e.g. <b>systemctl mask</b> <b>srp_daemon_port@mlx4_0:1</b>.</p>
<p>A list of all RDMA device and port number pairs can be obtained e.g. as follows:</p>
 <pre>$ (cd /sys/class/infiniband &gt;&amp;/dev/null &amp;&amp; for p in */ports/*; do
   [ -e &quot;$p&quot; ] &amp;&amp; echo &quot;${p/\/ports\//:}&quot;; done)
mlx4_0:1
mlx4_0:2
mlx4_1:1
mlx4_1:2</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-srp_daemon/">srp_daemon</a></b>(1), <b>srp_daemon.service</b>(5), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1)</p>
