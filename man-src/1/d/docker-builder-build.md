---

title: "docker-builder-build(1)"
name: "docker-builder-build"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-builder-build/"
description: "docker-builder-build – Build an image from a Dockerfile"
---

<p> docker-builder-build &#8211; Build an image from a Dockerfile </p>
<h2>SYNOPSIS</h2>
<p> <code>docker builder build [OPTIONS] PATH | URL | --</code> </p>
<h2>DESCRIPTION</h2>
<p> Build an image from a Dockerfile </p>
<h2>OPTIONS</h2>
<p> <code>--add-host</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Add a custom host-to-IP mapping (host:ip)</p>
<p> <code>--build-arg</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Set build-time variables</p>
<p> <code>--cache-from</code>=[] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Images to consider as cache sources</p>
<p> <code>--cgroup-parent</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Optional parent cgroup for the container</p>
<p> <code>--compress</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Compress the build context using gzip</p>
<p> <code>--cpu-period</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Limit the CPU CFS (Completely Fair Scheduler) period</p>
<p> <code>--cpu-quota</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Limit the CPU CFS (Completely Fair Scheduler) quota</p>
<p> <code>-c</code>, <code>--cpu-shares</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>CPU shares (relative weight)</p>
<p> <code>--cpuset-cpus</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>CPUs in which to allow execution (0-3, 0,1)</p>
<p> <code>--cpuset-mems</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>MEMs in which to allow execution (0-3, 0,1)</p>
<p> <code>--disable-content-trust</code>[=true] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Skip image verification</p>
<p> <code>-f</code>, <code>--file</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Name of the Dockerfile (Default is &#8216;PATH/Dockerfile&#8217;)</p>
<p> <code>--force-rm</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Always remove intermediate containers</p>
<p> <code>-h</code>, <code>--help</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>help for build</p>
<p> <code>--iidfile</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Write the image ID to the file</p>
<p> <code>--isolation</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Container isolation technology</p>
<p> <code>--label</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Set metadata for an image</p>
<p> <code>-m</code>, <code>--memory</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Memory limit</p>
<p> <code>--memory-swap</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Swap limit equal to memory plus swap: &#8216;-1&#8217; to enable unlimited swap</p>
<p> <code>--network</code>=&quot;default&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Set the networking mode for the RUN instructions during build</p>
<p> <code>--no-cache</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Do not use cache when building the image</p>
<p> <code>-o</code>, <code>--output</code>=[] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Output destination (format: type=local,dest=path)</p>
<p> <code>--platform</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Set platform if server is multi-platform capable</p>
<p> <code>--progress</code>=&quot;auto&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Set type of progress output (auto, plain, tty). Use plain to show container output</p>
<p> <code>--pull</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Always attempt to pull a newer version of the image</p>
<p> <code>-q</code>, <code>--quiet</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Suppress the build output and print image ID on success</p>
<p> <code>--rm</code>[=true] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Remove intermediate containers after a successful build</p>
<p> <code>--secret</code>=[] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Secret file to expose to the build (only if BuildKit enabled): id=mysecret,src=/local/secret</p>
<p> <code>--security-opt</code>=[] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Security options</p>
<p> <code>--shm-size</code>=0 <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Size of /dev/shm</p>
<p> <code>--squash</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Squash newly built layers into a single new layer</p>
<p> <code>--ssh</code>=[] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>SSH agent socket or keys to expose to the build (only if BuildKit enabled) (format: default|[=|[,]])</p>
<p> <code>-t</code>, <code>--tag</code>= <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Name and optionally a tag in the &#8216;name:tag&#8217; format</p>
<p> <code>--target</code>=&quot;&quot; <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Set the target build stage to build.</p>
<p> <code>--ulimit</code>=[] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Ulimit options</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-docker-builder/">docker-builder</a>(1)</code> </p>
