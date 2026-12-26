---

title: "docker-ps(1)"
name: "docker-ps"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-ps/"
description: "docker-ps – List containers"
---

<p>docker-ps – List containers</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker ps [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Alias for <b>docker container ls</b>.</p>

 <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--all</b>[=false] 	Show all containers (default shows just running)</p>

<p><b>-f</b>, <b>--filter</b>= 	Filter output based on conditions provided</p>

<p><b>--format</b>=&quot;&quot; 	Format output using a custom template: 'table': Print output in table format with column headers (default) 'table TEMPLATE': Print output in table format using the given Go template 'json': Print in JSON format 'TEMPLATE': Print output using the given Go template. Refer to https://docs.docker.com/go/formatting/ for more information about formatting output with templates</p>

<p><b>-n</b>, <b>--last</b>=-1 	Show n last created containers (includes all states)</p>

<p><b>-l</b>, <b>--latest</b>[=false] 	Show the latest created container (includes all states)</p>

<p><b>--no-trunc</b>[=false] 	Don't truncate output</p>

<p><b>-q</b>, <b>--quiet</b>[=false] 	Only display container IDs</p>

<p><b>-s</b>, <b>--size</b>[=false] 	Display total file sizes</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker/">docker</a>(1)</b></p>
