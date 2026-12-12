---

title: "docker-engine-check(1)"
name: "docker-engine-check"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-engine-check/"
description: "docker-engine-check – Check for available engine updates"
---

<p> docker-engine-check &#8211; Check for available engine updates </p>
<h2>SYNOPSIS</h2>
<p> <code>docker engine check [OPTIONS]</code> </p>
<h2>DESCRIPTION</h2>
<p> Check for available engine updates </p>
<h2>OPTIONS</h2>
<p> <code>--containerd</code>=&quot;&quot;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;override default location of containerd endpoint </p>
<p> <code>--downgrades</code>[=false]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;Report downgrades&nbsp;(default omits older versions) </p>
<p> <code>--engine-image</code>=&quot;&quot;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;Specify engine image&nbsp;(default uses the same image as currently running) </p>
<p> <code>--format</code>=&quot;&quot;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;Pretty-print updates using a Go template </p>
<p> <code>-h</code>, <code>--help</code>[=false]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;help for check </p>
<p> <code>--pre-releases</code>[=false]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;Include pre-release versions </p>
<p> <code>-q</code>, <code>--quiet</code>[=false]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;Only display available versions </p>
<p> <code>--registry-prefix</code>=&quot;docker.io/store/docker&quot;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;Override the existing location where engine images are pulled </p>
<p> <code>--upgrades</code>[=true]<br/>
&nbsp;&nbsp;&nbsp;&nbsp;Report available upgrades </p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-docker-engine/">docker-engine</a>(1)</code> </p>
