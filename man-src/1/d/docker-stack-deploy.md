---

title: "docker-stack-deploy(1)"
name: "docker-stack-deploy"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-stack-deploy/"
description: "docker-stack-deploy – Deploy a new stack or update an existing stack"
---

<p>docker-stack-deploy – Deploy a new stack or update an existing stack</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker stack deploy [OPTIONS] STACK</code></pre><h2>DESCRIPTION</h2>
<p>Deploy a new stack or update an existing stack</p>

 <h2>OPTIONS</h2>
<p><b>-c</b>, <b>--compose-file</b>=[] 	Path to a Compose file, or &quot;-&quot; to read from stdin</p>

<p><b>-d</b>, <b>--detach</b>[=true] 	Exit immediately instead of waiting for the stack services to converge</p>

<p><b>--prune</b>[=false] 	Prune services that are no longer referenced</p>

<p><b>-q</b>, <b>--quiet</b>[=false] 	Suppress progress output</p>

<p><b>--resolve-image</b>=&quot;always&quot; 	Query the registry to resolve image digest and supported platforms (&quot;always&quot;, &quot;changed&quot;, &quot;never&quot;)</p>

<p><b>--with-registry-auth</b>[=false] 	Send registry authentication details to Swarm agents</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-stack/">docker-stack</a>(1)</b></p>
