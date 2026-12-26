---

title: "docker-context-update(1)"
name: "docker-context-update"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-context-update/"
description: "docker-context-update – Update a context"
---

<p>docker-context-update – Update a context</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker context update [OPTIONS] CONTEXT</code></pre><h2>DESCRIPTION</h2>
<p>Update a context</p>

<p>Docker endpoint config:</p>

<p>NAME DESCRIPTION from Copy named context's Docker endpoint configuration host Docker endpoint on which to connect ca Trust certs signed only by this CA cert Path to TLS certificate file key Path to TLS key file skip-tls-verify Skip TLS certificate validation</p>

<p>Example:</p>

<p>$ docker context update my-context --description &quot;some description&quot; --docker &quot;host=tcp://myserver:2376,ca=~/ca-file,cert=~/cert-file,key=~/key-file&quot;</p>

 <h2>OPTIONS</h2>
<p><b>--description</b>=&quot;&quot; 	Description of the context</p>

<p><b>--docker</b>=[] 	set the docker endpoint</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-context/">docker-context</a>(1)</b></p>
