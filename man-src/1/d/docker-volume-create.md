---

title: "docker-volume-create(1)"
name: "docker-volume-create"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-volume-create/"
description: "docker-volume-create – Create a volume"
---

<p>docker-volume-create – Create a volume</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker volume create [OPTIONS] [VOLUME]</code></pre><h2>DESCRIPTION</h2>
<p>Creates a new volume that containers can consume and store data in. If a name is not specified, Docker generates a random name. You create a volume and then configure the container to use it, for example:</p>

<pre>$ docker volume create hello
hello
$ docker run -d -v hello:/world busybox ls /world
</pre>

<p>The mount is created inside the container's <b>/src</b> directory. Docker does not support relative paths for mount points inside the container.</p>

<p>Multiple containers can use the same volume in the same time period. This is useful if two containers need access to shared data. For example, if one container writes and the other reads the data.</p>
 <h2>Driver specific options</h2>
<p>Some volume drivers may take options to customize the volume creation. Use the <b>-o</b> or <b>--opt</b> flags to pass driver options:</p>

<pre>$ docker volume create --driver fake --opt tardis=blue --opt timey=wimey
</pre>

<p>These options are passed directly to the volume driver. Options for different volume drivers may do different things (or nothing at all).</p>

<p>The built-in <b>local</b> driver on Windows does not support any options.</p>

<p>The built-in <b>local</b> driver on Linux accepts options similar to the linux <b>mount</b> command:</p>

<pre>$ docker volume create --driver local --opt type=tmpfs --opt device=tmpfs --opt o=size=100m,uid=1000
</pre>

<p>Another example:</p>

<pre>$ docker volume create --driver local --opt type=btrfs --opt device=/dev/sda2
</pre>

 <h2>OPTIONS</h2>
<p><b>--availability</b>=&quot;active&quot; 	Cluster Volume availability (&quot;active&quot;, &quot;pause&quot;, &quot;drain&quot;)</p>

<p><b>-d</b>, <b>--driver</b>=&quot;local&quot; 	Specify volume driver name</p>

<p><b>--group</b>=&quot;&quot; 	Cluster Volume group (cluster volumes)</p>

<p><b>--label</b>= 	Set metadata for a volume</p>

<p><b>--limit-bytes</b>=0 	Minimum size of the Cluster Volume in bytes</p>

<p><b>-o</b>, <b>--opt</b>=map[] 	Set driver specific options</p>

<p><b>--required-bytes</b>=0 	Maximum size of the Cluster Volume in bytes</p>

<p><b>--scope</b>=&quot;single&quot; 	Cluster Volume access scope (&quot;single&quot;, &quot;multi&quot;)</p>

<p><b>--secret</b>=map[] 	Cluster Volume secrets</p>

<p><b>--sharing</b>=&quot;none&quot; 	Cluster Volume access sharing (&quot;none&quot;, &quot;readonly&quot;, &quot;onewriter&quot;, &quot;all&quot;)</p>

<p><b>--topology-preferred</b>= 	A topology that the Cluster Volume would be preferred in</p>

<p><b>--topology-required</b>= 	A topology that the Cluster Volume must be accessible from</p>

<p><b>--type</b>=&quot;block&quot; 	Cluster Volume access type (&quot;mount&quot;, &quot;block&quot;)</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-volume/">docker-volume</a>(1)</b></p>
