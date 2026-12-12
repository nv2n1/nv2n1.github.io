---

title: "docker-cp(1)"
name: "docker-cp"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-cp/"
description: "docker-cp – Copy files/folders between a container and the local filesystem"
---

<p> docker-cp &#8211; Copy files/folders between a container and the local filesystem </p>
<h2>SYNOPSIS</h2>
<p> <code>docker cp [OPTIONS] CONTAINER:SRC_PATH DEST_PATH|- <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>docker cp [OPTIONS] SRC_PATH|- CONTAINER:DEST_PATH</code></p>
<h2>DESCRIPTION</h2>
<p> Alias for docker container cp. </p>
<h2>OPTIONS</h2>
<p> <code>-a</code>, <code>--archive</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Archive mode (copy all uid/gid information)</p>
<p> <code>-L</code>, <code>--follow-link</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Always follow symbol link in SRC_PATH</p>
<p> <code>-h</code>, <code>--help</code>[=false] <tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>help for cp</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-docker/">docker</a>(1)</code> </p>
