---

title: "docker-stack-services(1)"
name: "docker-stack-services"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-stack-services/"
description: "docker-stack-services – List the services in the stack"
---

<p>docker-stack-services – List the services in the stack</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker stack services [OPTIONS] STACK</code></pre><h2>DESCRIPTION</h2>
<p>List the services in the stack</p>

 <h2>OPTIONS</h2>
<p><b>-f</b>, <b>--filter</b>= 	Filter output based on conditions provided</p>

<p><b>--format</b>=&quot;&quot; 	Format output using a custom template: 'table': Print output in table format with column headers (default) 'table TEMPLATE': Print output in table format using the given Go template 'json': Print in JSON format 'TEMPLATE': Print output using the given Go template. Refer to https://docs.docker.com/go/formatting/ for more information about formatting output with templates</p>

<p><b>-q</b>, <b>--quiet</b>[=false] 	Only display IDs</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-stack/">docker-stack</a>(1)</b></p>
