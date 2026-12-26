---

title: "docker-cp(1)"
name: "docker-cp"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-cp/"
description: "docker-cp – Copy files/folders between a container and the local filesystem"
---

<p>docker-cp – Copy files/folders between a container and the local filesystem</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker cp [OPTIONS] CONTAINER:SRC_PATH DEST_PATH|- docker cp [OPTIONS] SRC_PATH|- CONTAINER:DEST_PATH</code></pre><h2>DESCRIPTION</h2>
<p>Alias for <b>docker container cp</b>.</p>

 <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--archive</b>[=false] 	Archive mode (copy all uid/gid information)</p>

<p><b>-L</b>, <b>--follow-link</b>[=false] 	Always follow symlinks in SRC_PATH</p>

<p><b>-q</b>, <b>--quiet</b>[=false] 	Suppress progress output during copy. Progress output is automatically suppressed if no terminal is attached</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker/">docker</a>(1)</b></p>
