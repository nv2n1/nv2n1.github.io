---
title: "podman-pod-logs(1)"
name: "podman-pod-logs"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-pod-logs/"
description: "podman-pod-logs – Display logs for pod with one or more containers"
---

<p>podman-pod-logs – Display logs for pod with one or more containers</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman pod logs [options] pod</code></pre><h2>DESCRIPTION</h2>
<p>The podman pod logs command batch-retrieves whatever logs are present with all the containers of a pod. Pod logs can be filtered by container name or ID using flag <b>-c</b> or <b>--container</b> if needed.</p>

<p>Note: A long-running <b>podman pod log</b> command with a <b>-f</b> or <b>--follow</b> option needs to be reinvoked if a new container is added to the pod dynamically; otherwise, logs of newly added containers are not visible in the log stream.</p>
 <h2>OPTIONS</h2> <h3><b>--color</b></h3>
<p>Output the containers with different colors in the log.</p>
 <h3><b>--container</b>, <b>-c</b></h3>
<p>By default, <b>podman pod logs</b> retrieves logs for all the containers available within the pod, differentiated by the field <b>container</b>. However, there are use cases where the user wants to limit the log stream only to a particular container of a pod. For such cases, <b>-c</b> can be used like <b>podman pod logs -c ctrNameorID podname</b>.</p>
 <h3><b>--follow</b>, <b>-f</b></h3>
<p>Follow log output. Default is false.</p>

<p>Note: When following a pod which is removed by <b>podman pod rm</b> or removed on exit (<b>podman run --rm ...</b>), there is a chance that the log file is removed before <b>podman pod logs</b> reads the final content.</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the pod name or ID, use the last created pod. Note: the last started pod can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--names</b>, <b>-n</b></h3>
<p>Output the container names instead of the container IDs in the log.</p>
 <h3><b>--since</b>=<i>TIMESTAMP</i></h3>
<p>Show logs since TIMESTAMP. The --since option can be Unix timestamps, date formatted timestamps, or Go duration strings (e.g. 10m, 1h30m) computed relative to the client machine's time. Supported formats for date formatted time stamps include RFC3339Nano, RFC3339, 2006-01-02T15:04:05, 2006-01-02T15:04:05.999999999, 2006-01-02Z07:00, and 2006-01-02.</p>
 <h3><b>--tail</b>=<i>LINES</i></h3>
<p>Output the specified number of LINES at the end of the logs. LINES must be an integer. Defaults to -1, which prints all lines</p>
 <h3><b>--timestamps</b>, <b>-t</b></h3>
<p>Show timestamps in the log outputs. The default is false</p>
 <h3><b>--until</b>=<i>TIMESTAMP</i></h3>
<p>Show logs until TIMESTAMP. The --until option can be Unix timestamps, date formatted timestamps, or Go duration strings (e.g. 10m, 1h30m) computed relative to the client machine's time. Supported formats for date formatted time stamps include RFC3339Nano, RFC3339, 2006-01-02T15:04:05, 2006-01-02T15:04:05.999999999, 2006-01-02Z07:00, and 2006-01-02.</p>
 <h2>EXAMPLE</h2>
<p>To view a pod's logs:</p>

<pre>podman pod logs -t podIdorName
</pre>

<p>To view logs of a specific container on the pod:</p>

<pre>podman pod logs -c ctrIdOrName podIdOrName
</pre>

<p>To view all pod logs:</p>

<pre>podman pod logs -t --since 0 myserver-pod-1
</pre>

<p>To view a pod's logs since a certain time:</p>

<pre>podman pod logs -t --since 2017-08-07T10:10:09.055837383-04:00 myserver-pod-1
</pre>

<p>To view a pod's logs generated in the last 10 minutes:</p>

<pre>podman pod logs --since 10m myserver-pod-1
</pre>

<p>To view a pod's logs until 30 minutes ago:</p>

<pre>podman pod logs --until 30m myserver-pod-1
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-pod(1)</b>, <b>podman-pod-rm(1)</b>, <b>podman-logs(1)</b></p>
