---

title: "docker-images(1)"
name: "docker-images"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-images/"
description: "docker-images – List images"
---

<p>docker-images – List images</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker images [OPTIONS] [REPOSITORY[:TAG]]</code></pre><h2>DESCRIPTION</h2>
<p>Alias for <b>docker image ls</b>.</p>

 <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--all</b>[=false] 	Show all images (default hides intermediate and dangling images)</p>

<p><b>--digests</b>[=false] 	Show digests</p>

<p><b>-f</b>, <b>--filter</b>= 	Filter output based on conditions provided</p>

<p><b>--format</b>=&quot;&quot; 	Format output using a custom template: 'table': Print output in table format with column headers (default) 'table TEMPLATE': Print output in table format using the given Go template 'json': Print in JSON format 'TEMPLATE': Print output using the given Go template. Refer to https://docs.docker.com/go/formatting/ for more information about formatting output with templates</p>

<p><b>--no-trunc</b>[=false] 	Don't truncate output</p>

<p><b>-q</b>, <b>--quiet</b>[=false] 	Only show image IDs</p>

<p><b>--tree</b>[=false] 	List multi-platform images as a tree (EXPERIMENTAL)</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker/">docker</a>(1)</b></p>
