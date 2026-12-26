---

title: "docker-system-prune(1)"
name: "docker-system-prune"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-system-prune/"
description: "docker-system-prune – Remove unused data"
---

<p>docker-system-prune – Remove unused data</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker system prune [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Remove unused data</p>

 <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--all</b>[=false] 	Remove all unused images not just dangling ones</p>

<p><b>--filter</b>= 	Provide filter values (e.g. &quot;label==&quot;)</p>

<p><b>-f</b>, <b>--force</b>[=false] 	Do not prompt for confirmation</p>

<p><b>--volumes</b>[=false] 	Prune anonymous volumes</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-system/">docker-system</a>(1)</b></p>
