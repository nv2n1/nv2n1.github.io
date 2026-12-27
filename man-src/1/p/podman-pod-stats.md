---
title: "podman-pod-stats(1)"
name: "podman-pod-stats"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-pod-stats/"
description: "podman-pod-stats – Display a live stream of resource usage stats for containers in one or more pods"
---

<p>podman-pod-stats – Display a live stream of resource usage stats for containers in one or more pods</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman pod stats [options] [pod]</code></pre><h2>DESCRIPTION</h2>
<p>Display a live stream of containers in one or more pods resource usage statistics. Running rootless is only supported on cgroups v2.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Show all containers. Only running containers are shown by default</p>
 <h3><b>--format</b>=<i>template</i></h3>
<p>Pretty-print container statistics to JSON or using a Go template</p>

<p>Valid placeholders for the Go template are listed below:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Placeholder</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>.BlockIO</td> <td>Block IO</td> </tr> <tr> <td>.CID</td> <td>Container ID</td> </tr> <tr> <td>.CPU</td> <td>CPU percentage</td> </tr> <tr> <td>.Mem</td> <td>Memory percentage</td> </tr> <tr> <td>.MemUsage</td> <td>Memory usage</td> </tr> <tr> <td>.MemUsageBytes</td> <td>Memory usage (IEC)</td> </tr> <tr> <td>.Name</td> <td>Container Name</td> </tr> <tr> <td>.NetIO</td> <td>Network IO</td> </tr> <tr> <td>.PIDS</td> <td>Number of PIDs</td> </tr> <tr> <td>.Pod</td> <td>Pod ID</td> </tr>
</table>

<p>When using a Go template, precede the format with <b>table</b> to print headers.</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the pod name or ID, use the last created pod. Note: the last started pod can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--no-reset</b></h3>
<p>Do not clear the terminal/screen in between reporting intervals</p>
 <h3><b>--no-stream</b></h3>
<p>Disable streaming pod stats and only pull the first result, default setting is false</p>
 <h2>EXAMPLES</h2>
<p>List statistics about all pods without streaming:</p>

<pre># podman pod stats -a --no-stream
ID             NAME              CPU %   MEM USAGE / LIMIT   MEM %   NET IO    BLOCK IO   PIDS
a9f807ffaacd   frosty_hodgkin    --      3.092MB / 16.7GB    0.02%   -- / --   -- / --    2
3b33001239ee   sleepy_stallman   --      -- / --             --      -- / --   -- / --    --
</pre>

<p>List statistics about specified pod without streaming:</p>

<pre># podman pod stats --no-stream a9f80
ID             NAME             CPU %   MEM USAGE / LIMIT   MEM %   NET IO    BLOCK IO   PIDS
a9f807ffaacd   frosty_hodgkin   --      3.092MB / 16.7GB    0.02%   -- / --   -- / --    2
</pre>

<p>List statistics about specified pod in JSON format without streaming:</p>

<pre># podman pod stats --no-stream --format=json a9f80
[
    {
        &quot;id&quot;: &quot;a9f807ffaacd&quot;,
        &quot;name&quot;: &quot;frosty_hodgkin&quot;,
        &quot;cpu_percent&quot;: &quot;--&quot;,
        &quot;mem_usage&quot;: &quot;3.092MB / 16.7GB&quot;,
        &quot;mem_percent&quot;: &quot;0.02%&quot;,
        &quot;netio&quot;: &quot;-- / --&quot;,
        &quot;blocki&quot;: &quot;-- / --&quot;,
        &quot;pids&quot;: &quot;2&quot;
    }
]
</pre>

<p>List selected statistics formatted in a table about specified pod:</p>

<pre># podman pod stats --no-stream --format &quot;table {{.ID}} {{.Name}} {{.MemUsage}}&quot; 6eae
ID             NAME           MEM USAGE / LIMIT
6eae9e25a564   clever_bassi   3.031MB / 16.7GB
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-pod(1)</b></p>
 <h2>HISTORY</h2>
<p>February 2019, Originally compiled by Dan Walsh dwalsh@redhat.com ⟨mailto:dwalsh@redhat.com⟩</p>
