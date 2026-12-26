---

title: "docker-events(1)"
name: "docker-events"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-events/"
description: "docker-events – Get real time events from the server"
---

<p>docker-events – Get real time events from the server</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker events [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Alias for <b>docker system events</b>.</p>

 <h2>OPTIONS</h2>
<p><b>-f</b>, <b>--filter</b>= 	Filter output based on conditions provided</p>

<p><b>--format</b>=&quot;&quot; 	Format output using a custom template: 'json': Print in JSON format 'TEMPLATE': Print output using the given Go template. Refer to https://docs.docker.com/go/formatting/ for more information about formatting output with templates</p>

<p><b>--since</b>=&quot;&quot; 	Show all events created since timestamp</p>

<p><b>--until</b>=&quot;&quot; 	Stream events until this timestamp</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker/">docker</a>(1)</b></p>
