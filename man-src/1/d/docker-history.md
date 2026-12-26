---

title: "docker-history(1)"
name: "docker-history"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-history/"
description: "docker-history – Show the history of an image"
---

<p>docker-history – Show the history of an image</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker history [OPTIONS] IMAGE</code></pre><h2>DESCRIPTION</h2>
<p>Alias for <b>docker image history</b>.</p>

 <h2>OPTIONS</h2>
<p><b>--format</b>=&quot;&quot; 	Format output using a custom template: 'table': Print output in table format with column headers (default) 'table TEMPLATE': Print output in table format using the given Go template 'json': Print in JSON format 'TEMPLATE': Print output using the given Go template. Refer to https://docs.docker.com/go/formatting/ for more information about formatting output with templates</p>

<p><b>-H</b>, <b>--human</b>[=true] 	Print sizes and dates in human readable format</p>

<p><b>--no-trunc</b>[=false] 	Don't truncate output</p>

<p><b>--platform</b>=&quot;&quot; 	Show history for the given platform. Formatted as &quot;os[/arch[/variant]]&quot; (e.g., &quot;linux/amd64&quot;)</p>

<p><b>-q</b>, <b>--quiet</b>[=false] 	Only show image IDs</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker/">docker</a>(1)</b></p>
