---

title: "docker-swarm-join(1)"
name: "docker-swarm-join"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-swarm-join/"
description: "docker-swarm-join – Join a swarm as a node and/or manager"
---

<p> docker-swarm-join &#8211; Join a swarm as a node and/or manager </p>
<h2>SYNOPSIS</h2>
<p> <code>docker swarm join [OPTIONS] HOST:PORT</code> </p>
<h2>DESCRIPTION</h2>
<p> Join a swarm as a node and/or manager </p>
<h2>OPTIONS</h2>
<p> <code>--advertise-addr</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Advertised address (format: [:port])</p>
<p> <code>--availability</code>=&quot;active&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Availability of the node (&quot;active&quot;|&quot;pause&quot;|&quot;drain&quot;)</p>
<p> <code>--data-path-addr</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Address or interface to use for data path traffic (format: )</p>
<p> <code>-h</code>, <code>--help</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>help for join</p>
<p> <code>--listen-addr</code>=0.0.0.0:2377 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Listen address (format: [:port])</p>
<p> <code>--token</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Token for entry into the swarm</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-docker-swarm/">docker-swarm</a>(1)</code> </p>
