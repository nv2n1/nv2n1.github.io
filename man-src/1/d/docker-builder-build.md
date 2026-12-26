---

title: "docker-builder-build(1)"
name: "docker-builder-build"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-builder-build/"
description: "docker-builder-build – Build an image from a Dockerfile"
---

<p>docker-builder-build – Build an image from a Dockerfile</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker builder build [OPTIONS] PATH | URL | -</code></pre><h2>DESCRIPTION</h2>
<p>Build an image from a Dockerfile</p>

 <h2>OPTIONS</h2>
<p><b>--add-host</b>= 	Add a custom host-to-IP mapping (&quot;host:ip&quot;)</p>

<p><b>--build-arg</b>= 	Set build-time variables</p>

<p><b>--cache-from</b>=[] 	Images to consider as cache sources</p>

<p><b>--cgroup-parent</b>=&quot;&quot; 	Set the parent cgroup for the &quot;RUN&quot; instructions during build</p>

<p><b>--compress</b>[=false] 	Compress the build context using gzip</p>

<p><b>--cpu-period</b>=0 	Limit the CPU CFS (Completely Fair Scheduler) period</p>

<p><b>--cpu-quota</b>=0 	Limit the CPU CFS (Completely Fair Scheduler) quota</p>

<p><b>-c</b>, <b>--cpu-shares</b>=0 	CPU shares (relative weight)</p>

<p><b>--cpuset-cpus</b>=&quot;&quot; 	CPUs in which to allow execution (0-3, 0,1)</p>

<p><b>--cpuset-mems</b>=&quot;&quot; 	MEMs in which to allow execution (0-3, 0,1)</p>

<p><b>-f</b>, <b>--file</b>=&quot;&quot; 	Name of the Dockerfile (Default is &quot;PATH/Dockerfile&quot;)</p>

<p><b>--force-rm</b>[=false] 	Always remove intermediate containers</p>

<p><b>--iidfile</b>=&quot;&quot; 	Write the image ID to the file</p>

<p><b>--isolation</b>=&quot;&quot; 	Container isolation technology</p>

<p><b>--label</b>= 	Set metadata for an image</p>

<p><b>-m</b>, <b>--memory</b>=0 	Memory limit</p>

<p><b>--memory-swap</b>=0 	Swap limit equal to memory plus swap: -1 to enable unlimited swap</p>

<p><b>--network</b>=&quot;default&quot; 	Set the networking mode for the RUN instructions during build</p>

<p><b>--no-cache</b>[=false] 	Do not use cache when building the image</p>

<p><b>--platform</b>=&quot;&quot; 	Set platform if server is multi-platform capable</p>

<p><b>--pull</b>[=false] 	Always attempt to pull a newer version of the image</p>

<p><b>-q</b>, <b>--quiet</b>[=false] 	Suppress the build output and print image ID on success</p>

<p><b>--rm</b>[=true] 	Remove intermediate containers after a successful build</p>

<p><b>--security-opt</b>=[] 	Security options</p>

<p><b>--shm-size</b>=0 	Size of &quot;/dev/shm&quot;</p>

<p><b>--squash</b>[=false] 	Squash newly built layers into a single new layer</p>

<p><b>-t</b>, <b>--tag</b>= 	Name and optionally a tag in the &quot;name:tag&quot; format</p>

<p><b>--target</b>=&quot;&quot; 	Set the target build stage to build.</p>

<p><b>--ulimit</b>=[] 	Ulimit options</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-builder/">docker-builder</a>(1)</b></p>
