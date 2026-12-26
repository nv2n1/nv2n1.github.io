---

title: "docker-stats(1)"
name: "docker-stats"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-stats/"
description: "docker-stats – Display a live stream of container(s) resource usage statistics"
---

<p>docker-stats – Display a live stream of container(s) resource usage statistics</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker stats [OPTIONS] [CONTAINER...]</code></pre><h2>DESCRIPTION</h2>
<p>Alias for <b>docker container stats</b>.</p>

 <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--all</b>[=false] 	Show all containers (default shows just running)</p>

<p><b>--format</b>=&quot;&quot; 	Format output using a custom template: 'table': Print output in table format with column headers (default) 'table TEMPLATE': Print output in table format using the given Go template 'json': Print in JSON format 'TEMPLATE': Print output using the given Go template. Refer to https://docs.docker.com/go/formatting/ for more information about formatting output with templates</p>

<p><b>--no-stream</b>[=false] 	Disable streaming stats and only pull the first result</p>

<p><b>--no-trunc</b>[=false] 	Do not truncate output</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker/">docker</a>(1)</b></p>
