---

title: "docker-logs(1)"
name: "docker-logs"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-logs/"
description: "docker-logs – Fetch the logs of a container"
---

<p>docker-logs – Fetch the logs of a container</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker logs [OPTIONS] CONTAINER</code></pre><h2>DESCRIPTION</h2>
<p>Alias for <b>docker container logs</b>.</p>

 <h2>OPTIONS</h2>
<p><b>--details</b>[=false] 	Show extra details provided to logs</p>

<p><b>-f</b>, <b>--follow</b>[=false] 	Follow log output</p>

<p><b>--since</b>=&quot;&quot; 	Show logs since timestamp (e.g. &quot;2013-01-02T13:23:37Z&quot;) or relative (e.g. &quot;42m&quot; for 42 minutes)</p>

<p><b>-n</b>, <b>--tail</b>=&quot;all&quot; 	Number of lines to show from the end of the logs</p>

<p><b>-t</b>, <b>--timestamps</b>[=false] 	Show timestamps</p>

<p><b>--until</b>=&quot;&quot; 	Show logs before a timestamp (e.g. &quot;2013-01-02T13:23:37Z&quot;) or relative (e.g. &quot;42m&quot; for 42 minutes)</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker/">docker</a>(1)</b></p>
