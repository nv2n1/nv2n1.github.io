---

title: "docker-commit(1)"
name: "docker-commit"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-commit/"
description: "docker-commit – Create a new image from a container's changes"
---

<p>docker-commit – Create a new image from a container's changes</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker commit [OPTIONS] CONTAINER [REPOSITORY[:TAG]]</code></pre><h2>DESCRIPTION</h2>
<p>Alias for <b>docker container commit</b>.</p>

 <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--author</b>=&quot;&quot; 	Author (e.g., &quot;John Hannibal Smith hannibal@a-team.com ⟨mailto:hannibal@a-team.com⟩&quot;)</p>

<p><b>-c</b>, <b>--change</b>= 	Apply Dockerfile instruction to the created image</p>

<p><b>-m</b>, <b>--message</b>=&quot;&quot; 	Commit message</p>

<p><b>--no-pause</b>[=false] 	Disable pausing container during commit</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker/">docker</a>(1)</b></p>
