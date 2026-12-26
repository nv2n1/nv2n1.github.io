---

title: "docker-swarm-update(1)"
name: "docker-swarm-update"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-swarm-update/"
description: "docker-swarm-update – Update the swarm"
---

<p>docker-swarm-update – Update the swarm</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker swarm update [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Update the swarm</p>

 <h2>OPTIONS</h2>
<p><b>--autolock</b>[=false] 	Change manager autolocking setting (true|false)</p>

<p><b>--cert-expiry</b>=2160h0m0s 	Validity period for node certificates (ns|us|ms|s|m|h)</p>

<p><b>--dispatcher-heartbeat</b>=5s 	Dispatcher heartbeat period (ns|us|ms|s|m|h)</p>

<p><b>--external-ca</b>= 	Specifications of one or more certificate signing endpoints</p>

<p><b>--max-snapshots</b>=0 	Number of additional Raft snapshots to retain</p>

<p><b>--snapshot-interval</b>=10000 	Number of log entries between Raft snapshots</p>

<p><b>--task-history-limit</b>=5 	Task history retention limit</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-swarm/">docker-swarm</a>(1)</b></p>
