---

title: "docker-stack-ps(1)"
name: "docker-stack-ps"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-stack-ps/"
description: "docker-stack-ps – List the tasks in the stack"
---

<p>docker-stack-ps – List the tasks in the stack</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker stack ps [OPTIONS] STACK</code></pre><h2>DESCRIPTION</h2>
<p>List the tasks in the stack</p>

 <h2>OPTIONS</h2>
<p><b>-f</b>, <b>--filter</b>= 	Filter output based on conditions provided</p>

<p><b>--format</b>=&quot;&quot; 	Format output using a custom template: 'table': Print output in table format with column headers (default) 'table TEMPLATE': Print output in table format using the given Go template 'json': Print in JSON format 'TEMPLATE': Print output using the given Go template. Refer to https://docs.docker.com/go/formatting/ for more information about formatting output with templates</p>

<p><b>--no-resolve</b>[=false] 	Do not map IDs to Names</p>

<p><b>--no-trunc</b>[=false] 	Do not truncate output</p>

<p><b>-q</b>, <b>--quiet</b>[=false] 	Only display task IDs</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-stack/">docker-stack</a>(1)</b></p>
