---

title: "docker-context-create(1)"
name: "docker-context-create"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-context-create/"
description: "docker-context-create – Create a context"
---

<p>docker-context-create – Create a context</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker context create [OPTIONS] CONTEXT</code></pre><h2>DESCRIPTION</h2>
<p>Create a context</p>

<p>Docker endpoint config:</p>

<p>NAME DESCRIPTION from Copy named context's Docker endpoint configuration host Docker endpoint on which to connect ca Trust certs signed only by this CA cert Path to TLS certificate file key Path to TLS key file skip-tls-verify Skip TLS certificate validation</p>

<p>Example:</p>

<p>$ docker context create my-context --description &quot;some description&quot; --docker &quot;host=tcp://myserver:2376,ca=~/ca-file,cert=~/cert-file,key=~/key-file&quot;</p>

 <h2>OPTIONS</h2>
<p><b>--description</b>=&quot;&quot; 	Description of the context</p>

<p><b>--docker</b>=[] 	set the docker endpoint</p>

<p><b>--from</b>=&quot;&quot; 	create context from a named context</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-context/">docker-context</a>(1)</b></p>
