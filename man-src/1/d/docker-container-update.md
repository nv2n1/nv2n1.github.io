---

title: "docker-container-update(1)"
name: "docker-container-update"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-container-update/"
description: "docker-container-update – Update configuration of one or more containers"
---

<p>docker-container-update – Update configuration of one or more containers</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker container update [OPTIONS] CONTAINER [CONTAINER...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>docker container update</b> command dynamically updates container configuration. You can use this command to prevent containers from consuming too many resources from their Docker host. With a single command, you can place limits on a single container or on many. To specify more than one container, provide space-separated list of container names or IDs.</p>

  <h2>memory</h2>
<p>Memory limit (format: <b>&lt;number&gt;[&lt;unit&gt;]</b>, where unit = b, k, m or g)</p>

<p>Note that the memory should be smaller than the already set swap memory limit. If you want update a memory limit bigger than the already set swap memory limit, you should update swap memory limit at the same time. If you don't set swap memory limit on docker create/run but only memory limit, the swap memory is double the memory limit.</p>

 <h2>EXAMPLES</h2>
<p>The following sections illustrate ways to use this command.</p>
 <h3>Update a container's cpu-shares</h3>
<p>To limit a container's cpu-shares to 512, first identify the container name or ID. You can use <b>docker ps</b> to find these values. You can also use the ID returned from the <b>docker run</b> command. Then, do the following:</p>

<pre>$ docker container update --cpu-shares 512 abebf7571666
</pre>
 <h3>Update a container with cpu-shares and memory</h3>
<p>To update multiple resource configurations for multiple containers:</p>

<pre>$ docker container update --cpu-shares 512 -m 300M abebf7571666 hopeful_morse
</pre>
 <h3>Update a container's restart policy</h3>
<p>You can change a container's restart policy on a running container. The new restart policy takes effect instantly after you run <b>docker container update</b> on a container.</p>

<p>To update restart policy for one or more containers:</p>

<pre>$ docker container update --restart=on-failure:3 abebf7571666 hopeful_morse
</pre>

<p>Note that if the container is started with &quot;--rm&quot; flag, you cannot update the restart policy for it. The <b>AutoRemove</b> and <b>RestartPolicy</b> are mutually exclusive for the container.</p>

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
<p><b><a href="/docs/linux/man/1-docker-container/">docker-container</a>(1)</b></p>
