---

title: "docker-update(1)"
name: "docker-update"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-update/"
description: "docker-update – Update configuration of one or more containers"
---

<p>docker-update – Update configuration of one or more containers</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker update [OPTIONS] CONTAINER [CONTAINER...]</code></pre><h2>DESCRIPTION</h2>
<p>Alias for <b>docker container update</b>.</p>

 <h2>OPTIONS</h2>
<p><b>--blkio-weight</b>=0 	Block IO (relative weight), between 10 and 1000, or 0 to disable (default 0)</p>

<p><b>--cpu-period</b>=0 	Limit CPU CFS (Completely Fair Scheduler) period</p>

<p><b>--cpu-quota</b>=0 	Limit CPU CFS (Completely Fair Scheduler) quota</p>

<p><b>--cpu-rt-period</b>=0 	Limit the CPU real-time period in microseconds</p>

<p><b>--cpu-rt-runtime</b>=0 	Limit the CPU real-time runtime in microseconds</p>

<p><b>-c</b>, <b>--cpu-shares</b>=0 	CPU shares (relative weight)</p>

<p><b>--cpus</b>= 	Number of CPUs</p>

<p><b>--cpuset-cpus</b>=&quot;&quot; 	CPUs in which to allow execution (0-3, 0,1)</p>

<p><b>--cpuset-mems</b>=&quot;&quot; 	MEMs in which to allow execution (0-3, 0,1)</p>

<p><b>-m</b>, <b>--memory</b>=0 	Memory limit</p>

<p><b>--memory-reservation</b>=0 	Memory soft limit</p>

<p><b>--memory-swap</b>=0 	Swap limit equal to memory plus swap: -1 to enable unlimited swap</p>

<p><b>--pids-limit</b>=0 	Tune container pids limit (set -1 for unlimited)</p>

<p><b>--restart</b>=&quot;&quot; 	Restart policy to apply when a container exits</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker/">docker</a>(1)</b></p>
