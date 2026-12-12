---

title: "docker-swarm-init(1)"
name: "docker-swarm-init"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-swarm-init/"
description: "docker-swarm-init – Initialize a swarm"
---

<p> docker-swarm-init &#8211; Initialize a swarm </p>
<h2>SYNOPSIS</h2>
<p> <code>docker swarm init [OPTIONS]</code> </p>
<h2>DESCRIPTION</h2>
<p> Initialize a swarm </p>
<h2>OPTIONS</h2>
<p> <code>--advertise-addr</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Advertised address (format: [:port])</p>
<p> <code>--autolock</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Enable manager autolocking (requiring an unlock key to start a stopped manager)</p>
<p> <code>--availability</code>=&quot;active&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Availability of the node (&quot;active&quot;|&quot;pause&quot;|&quot;drain&quot;)</p>
<p> <code>--cert-expiry</code>=2160h0m0s <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Validity period for node certificates (ns|us|ms|s|m|h)</p>
<p> <code>--data-path-addr</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Address or interface to use for data path traffic (format: )</p>
<p> <code>--data-path-port</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Port number to use for data path traffic (1024 &#8211; 49151). If no value is set or is set to 0, the default port (4789) is used.</p>
<p> <code>--default-addr-pool</code>=[] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>default address pool in CIDR format</p>
<p> <code>--default-addr-pool-mask-length</code>=24 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>default address pool subnet mask length</p>
<p> <code>--dispatcher-heartbeat</code>=5s <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Dispatcher heartbeat period (ns|us|ms|s|m|h)</p>
<p> <code>--external-ca</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Specifications of one or more certificate signing endpoints</p>
<p> <code>--force-new-cluster</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Force create a new cluster from current state</p>
<p> <code>-h</code>, <code>--help</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>help for init</p>
<p> <code>--listen-addr</code>=0.0.0.0:2377 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Listen address (format: [:port])</p>
<p> <code>--max-snapshots</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Number of additional Raft snapshots to retain</p>
<p> <code>--snapshot-interval</code>=10000 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Number of log entries between Raft snapshots</p>
<p> <code>--task-history-limit</code>=5 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Task history retention limit</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-docker-swarm/">docker-swarm</a>(1)</code> </p>
