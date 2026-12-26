---

title: "docker-volume-inspect(1)"
name: "docker-volume-inspect"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-volume-inspect/"
description: "docker-volume-inspect – Display detailed information on one or more volumes"
---

<p>docker-volume-inspect – Display detailed information on one or more volumes</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker volume inspect [OPTIONS] VOLUME [VOLUME...]</code></pre><h2>DESCRIPTION</h2>
<p>Returns information about one or more volumes. By default, this command renders all results in a JSON array. You can specify an alternate format to execute a given template is executed for each result. Go's https://pkg.go.dev/text/template package describes all the details of the format.</p>

 <h2>OPTIONS</h2>
<p><b>-f</b>, <b>--format</b>=&quot;&quot; 	Format output using a custom template: 'json': Print in JSON format 'TEMPLATE': Print output using the given Go template. Refer to https://docs.docker.com/go/formatting/ for more information about formatting output with templates</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-volume/">docker-volume</a>(1)</b></p>
