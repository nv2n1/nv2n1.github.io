---

title: "docker-swarm-init(1)"
name: "docker-swarm-init"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-swarm-init/"
description: "docker-swarm-init – Initialize a swarm"
---

<p>docker-swarm-init – Initialize a swarm</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker swarm init [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Initialize a swarm</p>

 <h2>OPTIONS</h2>
<p><b>--advertise-addr</b>=&quot;&quot; 	Advertised address (format: &quot;[:port]&quot;)</p>

<p><b>--autolock</b>[=false] 	Enable manager autolocking (requiring an unlock key to start a stopped manager)</p>

<p><b>--availability</b>=&quot;active&quot; 	Availability of the node (&quot;active&quot;, &quot;pause&quot;, &quot;drain&quot;)</p>

<p><b>--cert-expiry</b>=2160h0m0s 	Validity period for node certificates (ns|us|ms|s|m|h)</p>

<p><b>--data-path-addr</b>=&quot;&quot; 	Address or interface to use for data path traffic (format: &quot;&quot;)</p>

<p><b>--data-path-port</b>=0 	Port number to use for data path traffic (1024 - 49151). If no value is set or is set to 0, the default port (4789) is used.</p>

<p><b>--default-addr-pool</b>=[] 	default address pool in CIDR format</p>

<p><b>--default-addr-pool-mask-length</b>=24 	default address pool subnet mask length</p>

<p><b>--dispatcher-heartbeat</b>=5s 	Dispatcher heartbeat period (ns|us|ms|s|m|h)</p>

<p><b>--external-ca</b>= 	Specifications of one or more certificate signing endpoints</p>

<p><b>--force-new-cluster</b>[=false] 	Force create a new cluster from current state</p>

<p><b>--listen-addr</b>=0.0.0.0:2377 	Listen address (format: &quot;[:port]&quot;)</p>

<p><b>--max-snapshots</b>=0 	Number of additional Raft snapshots to retain</p>

<p><b>--snapshot-interval</b>=10000 	Number of log entries between Raft snapshots</p>

<p><b>--task-history-limit</b>=5 	Task history retention limit</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-swarm/">docker-swarm</a>(1)</b></p>
