---

title: "docker-image-inspect(1)"
name: "docker-image-inspect"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-image-inspect/"
description: "docker-image-inspect – Display detailed information on one or more images"
---

<p>docker-image-inspect – Display detailed information on one or more images</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker image inspect [OPTIONS] IMAGE [IMAGE...]</code></pre><h2>DESCRIPTION</h2>
<p>Display detailed information on one or more images</p>

 <h2>OPTIONS</h2>
<p><b>-f</b>, <b>--format</b>=&quot;&quot; 	Format output using a custom template: 'json': Print in JSON format 'TEMPLATE': Print output using the given Go template. Refer to https://docs.docker.com/go/formatting/ for more information about formatting output with templates</p>

<p><b>--platform</b>=&quot;&quot; 	Inspect a specific platform of the multi-platform image. If the image or the server is not multi-platform capable, the command will error out if the platform does not match. 'os[/arch[/variant]]': Explicit platform (eg. linux/amd64)</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-image/">docker-image</a>(1)</b></p>
