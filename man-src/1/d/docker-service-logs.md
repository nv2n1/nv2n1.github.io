---

title: "docker-service-logs(1)"
name: "docker-service-logs"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-service-logs/"
description: "docker-service-logs – Fetch the logs of a service or task"
---

<p>docker-service-logs – Fetch the logs of a service or task</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker service logs [OPTIONS] SERVICE|TASK</code></pre><h2>DESCRIPTION</h2>
<p>Fetch the logs of a service or task</p>

 <h2>OPTIONS</h2>
<p><b>--details</b>[=false] 	Show extra details provided to logs</p>

<p><b>-f</b>, <b>--follow</b>[=false] 	Follow log output</p>

<p><b>--no-resolve</b>[=false] 	Do not map IDs to Names in output</p>

<p><b>--no-task-ids</b>[=false] 	Do not include task IDs in output</p>

<p><b>--no-trunc</b>[=false] 	Do not truncate output</p>

<p><b>--raw</b>[=false] 	Do not neatly format logs</p>

<p><b>--since</b>=&quot;&quot; 	Show logs since timestamp (e.g. &quot;2013-01-02T13:23:37Z&quot;) or relative (e.g. &quot;42m&quot; for 42 minutes)</p>

<p><b>-n</b>, <b>--tail</b>=&quot;all&quot; 	Number of lines to show from the end of the logs</p>

<p><b>-t</b>, <b>--timestamps</b>[=false] 	Show timestamps</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-service/">docker-service</a>(1)</b></p>
