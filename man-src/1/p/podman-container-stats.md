---
title: "podman-container-stats(1)"
name: "podman-container-stats"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-container-stats/"
description: "podman-stats – Display a live stream of one or more container's resource usage statistics"
---

<p>podman-stats – Display a live stream of one or more container's resource usage statistics</p>
 <h2>SYNOPSIS</h2>
<p>podman stats [options] [container]</p><p>podman container stats [options] [container]</p><h2>DESCRIPTION</h2>
<p>Display a live stream of one or more containers' resource usage statistics</p>

<p>Note: Podman stats does not work in rootless environments that use cgroups v1. Podman stats relies on cgroup information for statistics, and cgroup v1 is not supported for rootless use cases.</p>

<p>Note: Rootless environments that use cgroups v2 are not able to report statistics about their networking usage.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Show all containers. Only running containers are shown by default</p>
 <h3><b>--format</b>=<i>template</i></h3>
<p>Pretty-print container statistics to JSON or using a Go template</p>

<p>Valid placeholders for the Go template are listed below:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Placeholder</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>.AvgCPU</td> <td>Average CPU, full precision float</td> </tr> <tr> <td>.AVGCPU</td> <td>Average CPU, formatted as a percent</td> </tr> <tr> <td>.BlockInput</td> <td>Total data read from block device</td> </tr> <tr> <td>.BlockIO</td> <td>Total data read/total data written to block device</td> </tr> <tr> <td>.BlockOutput</td> <td>Total data written to block device</td> </tr> <tr> <td>.ContainerID</td> <td>Container ID, full (untruncated) hash</td> </tr> <tr> <td>.ContainerStats ...</td> <td>Nested structure, for experts only</td> </tr> <tr> <td>.CPU</td> <td>Percent CPU, full precision float</td> </tr> <tr> <td>.CPUNano</td> <td>CPU Usage, total, in nanoseconds</td> </tr> <tr> <td>.CPUPerc</td> <td>Percentage of CPU used</td> </tr> <tr> <td>.CPUSystemNano</td> <td>CPU Usage, kernel, in nanoseconds</td> </tr> <tr> <td>.Duration</td> <td>Same as CPUNano</td> </tr> <tr> <td>.ID</td> <td>Container ID, truncated</td> </tr> <tr> <td>.MemLimit</td> <td>Memory limit, in bytes</td> </tr> <tr> <td>.MemPerc</td> <td>Memory percentage used</td> </tr> <tr> <td>.MemUsage</td> <td>Memory usage</td> </tr> <tr> <td>.MemUsageBytes</td> <td>Memory usage (IEC)</td> </tr> <tr> <td>.Name</td> <td>Container Name</td> </tr> <tr> <td>.NetIO</td> <td>Network IO</td> </tr> <tr> <td>.Network ...</td> <td>Network I/O, separated by network interface</td> </tr> <tr> <td>.PerCPU</td> <td>CPU time consumed by all tasks [1]</td> </tr> <tr> <td>.PIDs</td> <td>Number of PIDs</td> </tr> <tr> <td>.PIDS</td> <td>Number of PIDs (yes, we know this is a dup)</td> </tr> <tr> <td>.SystemNano</td> <td>Current system datetime, nanoseconds since epoch</td> </tr> <tr> <td>.Up</td> <td>Duration (CPUNano), in human-readable form</td> </tr> <tr> <td>.UpTime</td> <td>Same as Up</td> </tr>
</table>

<p>[1] Cgroups V1 only</p>

<p>When using a Go template, precede the format with <b>table</b> to print headers.</p>
 <h3><b>--interval</b>, <b>-i</b>=<i>seconds</i></h3>
<p>Time in seconds between stats reports, defaults to 5 seconds.</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the container name or ID, use the last created container. Note: the last started container can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--no-reset</b></h3>
<p>Do not clear the terminal/screen in between reporting intervals</p>
 <h3><b>--no-stream</b></h3>
<p>Disable streaming stats and only pull the first result, default setting is false</p>
 <h3><b>--no-trunc</b></h3>
<p>Do not truncate output</p>
 <h2>EXAMPLE</h2>
<p>List statistics about all running containers without streaming mode:</p>

<pre># podman stats -a --no-stream
ID             NAME              CPU %   MEM USAGE / LIMIT   MEM %   NET IO    BLOCK IO   PIDS
a9f807ffaacd   frosty_hodgkin    --      3.092MB / 16.7GB    0.02%   -- / --   -- / --    2
3b33001239ee   sleepy_stallman   --      -- / --             --      -- / --   -- / --    --
</pre>

<p>List the specified container's statistics in streaming mode:</p>

<pre># podman stats a9f80
ID             NAME             CPU %   MEM USAGE / LIMIT   MEM %   NET IO    BLOCK IO   PIDS
a9f807ffaacd   frosty_hodgkin   --      3.092MB / 16.7GB    0.02%   -- / --   -- / --    2
</pre>

<p>List the specified statistics about the specified container in table format:</p>

<pre>$ podman stats --no-trunc 3667 --format 'table {{ .ID }} {{ .MemUsage }}'
ID                                                                MEM USAGE / LIMIT
3667c6aacb06aac2eaffce914c01736420023d56ef9b0f4cfe58b6d6a78b7503  49.15kB / 67.17GB
</pre>

<p>List the specified container statistics in JSON format:</p>

<pre># podman stats --no-stream --format=json a9f80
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

<p>List the specified container statistics in table format:</p>

<pre># podman stats --no-stream --format &quot;table {{.ID}} {{.Name}} {{.MemUsage}}&quot; 6eae
ID             NAME           MEM USAGE / LIMIT
6eae9e25a564   clever_bassi   3.031MB / 16.7GB
</pre>

<p>Note: When using a slirp4netns network with the rootlesskit port handler, the traffic sent via the port forwarding is accounted to the <b>lo</b> device. Traffic accounted to <b>lo</b> is not accounted in the stats output.</p>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b></p>
 <h2>HISTORY</h2>
<p>July 2017, Originally compiled by Ryan Cole rycole@redhat.com ⟨mailto:rycole@redhat.com⟩</p>
