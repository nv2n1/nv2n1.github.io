---

title: "docker-container-logs(1)"
name: "docker-container-logs"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-container-logs/"
description: "docker-container-logs – Fetch the logs of a container"
---

<p>docker-container-logs – Fetch the logs of a container</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker container logs [OPTIONS] CONTAINER</code></pre><h2>DESCRIPTION</h2>
<p>The <b>docker container logs</b> command batch-retrieves whatever logs are present for a container at the time of execution. This does not guarantee execution order when combined with a docker run (i.e., your run may not have generated any logs at the time you execute docker container logs).</p>

<p>The <b>docker container logs --follow</b> command combines commands <b>docker container logs</b> and <b>docker attach</b>. It will first return all logs from the beginning and then continue streaming new output from the container's stdout and stderr.</p>

<p><b>Warning</b>: This command works only for the <b>json-file</b> or <b>journald</b> logging drivers.</p>

<p>The <b>--since</b> and <b>--until</b> options can be Unix timestamps, date formatted timestamps, or Go duration strings supported by ParseDuration ⟨https://pkg.go.dev/time#ParseDuration⟩ (e.g. <b>10m</b>, <b>1h30m</b>) computed relative to the client machine's time. Supported formats for date formatted time stamps include RFC3339Nano, RFC3339, <b>2006-01-02T15:04:05</b>, <b>2006-01-02T15:04:05.999999999</b>, <b>2006-01-02T07:00</b>, and <b>2006-01-02</b>. The local timezone on the client will be used if you do not provide either a <b>Z</b> or a <b>+-00:00</b> timezone offset at the end of the timestamp. When providing Unix timestamps enter seconds[.nanoseconds], where seconds is the number of seconds that have elapsed since January 1, 1970 (midnight UTC/GMT), not counting leap seconds (aka Unix epoch or Unix time), and the optional .nanoseconds field is a fraction of a second no more than nine digits long. You can combine the <b>--since</b> or <b>--until</b> options with either or both of the <b>--follow</b> or <b>--tail</b> options.</p>

<p>The <b>docker container logs --details</b> command will add on extra attributes, such as environment variables and labels, provided to <b>--log-opt</b> when creating the container.</p>

<p>In order to retrieve logs before a specific point in time, run:</p>

<pre>$ docker run --name test -d busybox sh -c &quot;while true; do $(echo date); sleep 1; done&quot;
$ date
Tue 14 Nov 2017 16:40:00 CET
$ docker logs -f --until=2s test
Tue 14 Nov 2017 16:40:00 CET
Tue 14 Nov 2017 16:40:01 CET
Tue 14 Nov 2017 16:40:02 CET
</pre>

 <h2>OPTIONS</h2>
<p><b>--details</b>[=false] 	Show extra details provided to logs</p>

<p><b>-f</b>, <b>--follow</b>[=false] 	Follow log output</p>

<p><b>--since</b>=&quot;&quot; 	Show logs since timestamp (e.g. &quot;2013-01-02T13:23:37Z&quot;) or relative (e.g. &quot;42m&quot; for 42 minutes)</p>

<p><b>-n</b>, <b>--tail</b>=&quot;all&quot; 	Number of lines to show from the end of the logs</p>

<p><b>-t</b>, <b>--timestamps</b>[=false] 	Show timestamps</p>

<p><b>--until</b>=&quot;&quot; 	Show logs before a timestamp (e.g. &quot;2013-01-02T13:23:37Z&quot;) or relative (e.g. &quot;42m&quot; for 42 minutes)</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-container/">docker-container</a>(1)</b></p>
