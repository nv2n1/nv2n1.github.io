---

title: "docker-rmi(1)"
name: "docker-rmi"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-rmi/"
description: "docker-rmi – Remove one or more images"
---

<p>docker-rmi – Remove one or more images</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker rmi [OPTIONS] IMAGE [IMAGE...]</code></pre><h2>DESCRIPTION</h2>
<p>Alias for <b>docker image rm</b>.</p>

 <h2>OPTIONS</h2>
<p><b>-f</b>, <b>--force</b>[=false] 	Force removal of the image</p>

<p><b>--no-prune</b>[=false] 	Do not delete untagged parents</p>

<p><b>--platform</b>=[] 	Remove only the given platform variant. Formatted as &quot;os[/arch[/variant]]&quot; (e.g., &quot;linux/amd64&quot;)</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker/">docker</a>(1)</b></p>
