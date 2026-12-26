---

title: "docker-swarm-join(1)"
name: "docker-swarm-join"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-swarm-join/"
description: "docker-swarm-join – Join a swarm as a node and/or manager"
---

<p>docker-swarm-join – Join a swarm as a node and/or manager</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker swarm join [OPTIONS] HOST:PORT</code></pre><h2>DESCRIPTION</h2>
<p>Join a swarm as a node and/or manager</p>

 <h2>OPTIONS</h2>
<p><b>--advertise-addr</b>=&quot;&quot; 	Advertised address (format: &quot;[:port]&quot;)</p>

<p><b>--availability</b>=&quot;active&quot; 	Availability of the node (&quot;active&quot;, &quot;pause&quot;, &quot;drain&quot;)</p>

<p><b>--data-path-addr</b>=&quot;&quot; 	Address or interface to use for data path traffic (format: &quot;&quot;)</p>

<p><b>--listen-addr</b>=0.0.0.0:2377 	Listen address (format: &quot;[:port]&quot;)</p>

<p><b>--token</b>=&quot;&quot; 	Token for entry into the swarm</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-swarm/">docker-swarm</a>(1)</b></p>
