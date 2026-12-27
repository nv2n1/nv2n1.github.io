---
title: "podman-container-wait(1)"
name: "podman-container-wait"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-container-wait/"
description: "podman-wait – Wait on one or more containers to stop and print their exit codes"
---

<p>podman-wait – Wait on one or more containers to stop and print their exit codes</p>
 <h2>SYNOPSIS</h2>
<p>podman wait [options] container [...]</p><p>podman container wait [options] container [...]</p><h2>DESCRIPTION</h2>
<p>Waits on one or more containers to stop. The container can be referred to by its name or ID. In the case of multiple containers, Podman waits on each consecutively. After all conditions are satisfied, the containers' return codes are printed separated by newline in the same order as they were given to the command. An exit code of -1 is emitted for all conditions other than &quot;stopped&quot; and &quot;exited&quot;.</p>

<p>When waiting for containers with a restart policy of <b>always</b> or <b>on-failure</b>, such as those created by <b>podman kube play</b>, the containers may be repeatedly exiting and restarting, possibly with different exit codes. <b>podman wait</b> will only display and detect the first exit after the wait command was started.</p>

<p>When running a container with podman run --rm wait does not wait for the container to be fully removed. To wait for the removal of a container use <b>--condition=removing</b>.</p>
 <h2>OPTIONS</h2> <h3><b>--condition</b>=<i>state</i></h3>
<p>Container state or condition to wait for. Can be specified multiple times where at least one condition must match for the command to return. Supported values are &quot;configured&quot;, &quot;created&quot;, &quot;exited&quot;, &quot;healthy&quot;, &quot;initialized&quot;, &quot;paused&quot;, &quot;removing&quot;, &quot;running&quot;, &quot;stopped&quot;, &quot;stopping&quot;, &quot;unhealthy&quot;. The default condition is &quot;stopped&quot;.</p>
 <h3><b>--exit-first-match</b></h3>
<p>Wait for exit of first container which matches conditions, ignore other ones.</p>
 <h3><b>--help</b>, <b>-h</b></h3>
<p>Print usage statement</p>
 <h3><b>--ignore</b></h3>
<p>Ignore errors when a specified container is missing and mark its return code as -1.</p>
 <h3><b>--interval</b>, <b>-i</b>=<i>duration</i></h3>
<p>Time interval to wait before polling for completion. A duration string is a sequence of decimal numbers, each with optional fraction and a unit suffix, such as &quot;300ms&quot;, &quot;-1.5h&quot; or &quot;2h45m&quot;. Valid time units are &quot;ns&quot;, &quot;us&quot; (or &quot;µs&quot;), &quot;ms&quot;, &quot;s&quot;, &quot;m&quot;, &quot;h&quot;. Time unit defaults to &quot;ms&quot;.</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the container name or ID, use the last created container. Note: the last started container can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h2>EXAMPLES</h2>
<p>Wait for the specified container to exit.</p>

<pre>$ podman wait mywebserver
0
</pre>

<p>Wait for the latest container to exit. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>

<pre>$ podman wait --latest
0
</pre>

<p>Wait for the container to exit, checking every two seconds.</p>

<pre>$ podman wait --interval 2s mywebserver
0
</pre>

<p>Wait for the container by ID. This container exits with error status 1:</p>

<pre>$ podman wait 860a4b23
1
</pre>

<p>Wait for both specified containers to exit.</p>

<pre>$ podman wait mywebserver myftpserver
0
125
</pre>

<p>Wait for the named container to exit, but do not fail if the container does not exist.</p>

<pre>$ podman wait --ignore does-not-exist
-1
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b></p>
 <h2>HISTORY</h2>
<p>September 2017, Originally compiled by Brent Baudebbaude@redhat.com ⟨mailto:bbaude@redhat.com⟩</p>
