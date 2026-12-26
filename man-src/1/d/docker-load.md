---

title: "docker-load(1)"
name: "docker-load"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-load/"
description: "docker-load – Load an image from a tar archive or STDIN"
---

<p>docker-load – Load an image from a tar archive or STDIN</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker load [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Alias for <b>docker image load</b>.</p>

 <h2>OPTIONS</h2>
<p><b>-i</b>, <b>--input</b>=&quot;&quot; 	Read from tar archive file, instead of STDIN</p>

<p><b>--platform</b>=[] 	Load only the given platform(s). Formatted as a comma-separated list of &quot;os[/arch[/variant]]&quot; (e.g., &quot;linux/amd64,linux/arm64/v8&quot;).</p>

<p><b>-q</b>, <b>--quiet</b>[=false] 	Suppress the load output</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker/">docker</a>(1)</b></p>
