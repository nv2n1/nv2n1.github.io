---

title: "docker-push(1)"
name: "docker-push"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-push/"
description: "docker-push – Upload an image to a registry"
---

<p>docker-push – Upload an image to a registry</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker push [OPTIONS] NAME[:TAG]</code></pre><h2>DESCRIPTION</h2>
<p>Alias for <b>docker image push</b>.</p>

 <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--all-tags</b>[=false] 	Push all tags of an image to the repository</p>

<p><b>--platform</b>=&quot;&quot; 	Push a platform-specific manifest as a single-platform image to the registry. Image index won't be pushed, meaning that other manifests, including attestations won't be preserved. 'os[/arch[/variant]]': Explicit platform (eg. linux/amd64)</p>

<p><b>-q</b>, <b>--quiet</b>[=false] 	Suppress verbose output</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker/">docker</a>(1)</b></p>
