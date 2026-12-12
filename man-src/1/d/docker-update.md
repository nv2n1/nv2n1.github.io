---

title: "docker-update(1)"
name: "docker-update"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-update/"
description: "docker-update – Update configuration of one or more containers"
---

<p> docker-update &#8211; Update configuration of one or more containers </p>
<h2>SYNOPSIS</h2>
<p> <code>docker update [OPTIONS] CONTAINER [CONTAINER&#8230;]</code> </p>
<h2>DESCRIPTION</h2>
<p> Alias for docker container update. </p>
<h2>OPTIONS</h2>
<p> <code>--blkio-weight</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Block IO (relative weight), between 10 and 1000, or 0 to disable (default 0)</p>
<p> <code>--cpu-period</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Limit CPU CFS (Completely Fair Scheduler) period</p>
<p> <code>--cpu-quota</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Limit CPU CFS (Completely Fair Scheduler) quota</p>
<p> <code>--cpu-rt-period</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Limit the CPU real-time period in microseconds</p>
<p> <code>--cpu-rt-runtime</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Limit the CPU real-time runtime in microseconds</p>
<p> <code>-c</code>, <code>--cpu-shares</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>CPU shares (relative weight)</p>
<p> <code>--cpus</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Number of CPUs</p>
<p> <code>--cpuset-cpus</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>CPUs in which to allow execution (0-3, 0,1)</p>
<p> <code>--cpuset-mems</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>MEMs in which to allow execution (0-3, 0,1)</p>
<p> <code>-h</code>, <code>--help</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>help for update</p>
<p> <code>--kernel-memory</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Kernel memory limit</p>
<p> <code>-m</code>, <code>--memory</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Memory limit</p>
<p> <code>--memory-reservation</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Memory soft limit</p>
<p> <code>--memory-swap</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Swap limit equal to memory plus swap: &#8216;-1&#8217; to enable unlimited swap</p>
<p> <code>--pids-limit</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Tune container pids limit (set -1 for unlimited)</p>
<p> <code>--restart</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Restart policy to apply when a container exits</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-docker/">docker</a>(1)</code> </p>
