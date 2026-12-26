---

title: "docker-builder-prune(1)"
name: "docker-builder-prune"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-builder-prune/"
description: "docker-builder-prune – Remove build cache"
---

<p>docker-builder-prune – Remove build cache</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker builder prune</code></pre><h2>DESCRIPTION</h2>
<p>Remove build cache</p>

 <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--all</b>[=false] 	Remove all unused build cache, not just dangling ones</p>

<p><b>--filter</b>= 	Provide filter values (e.g. &quot;until=24h&quot;)</p>

<p><b>-f</b>, <b>--force</b>[=false] 	Do not prompt for confirmation</p>

<p><b>--keep-storage</b>=0 	Amount of disk space to keep for cache</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-builder/">docker-builder</a>(1)</b></p>
