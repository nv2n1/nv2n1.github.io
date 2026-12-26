---

title: "docker-image-save(1)"
name: "docker-image-save"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-image-save/"
description: "docker-image-save – Save one or more images to a tar archive (streamed to STDOUT by default)"
---

<p>docker-image-save – Save one or more images to a tar archive (streamed to STDOUT by default)</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker image save [OPTIONS] IMAGE [IMAGE...]</code></pre><h2>DESCRIPTION</h2>
<p>Produces a tarred repository to the standard output stream. Contains all parent layers, and all tags + versions, or specified repo:tag.</p>

<p>Stream to a file instead of STDOUT by using <b>-o</b>.</p>

 <h2>EXAMPLES</h2>
<p>Save all fedora repository images to a fedora-all.tar and save the latest fedora image to a fedora-latest.tar:</p>

<pre>$ docker image save fedora &gt; fedora-all.tar
$ docker image save --output=fedora-latest.tar fedora:latest
$ ls -sh fedora-all.tar
721M fedora-all.tar
$ ls -sh fedora-latest.tar
367M fedora-latest.tar
</pre>

 <h2>See also</h2>
<p><b><a href="/docs/linux/man/1-docker-image-load/">docker-image-load</a>(1)</b> to load an image from a tar archive on STDIN.</p>

 <h2>OPTIONS</h2>
<p><b>-o</b>, <b>--output</b>=&quot;&quot; 	Write to a file, instead of STDOUT</p>

<p><b>--platform</b>=[] 	Save only the given platform(s). Formatted as a comma-separated list of &quot;os[/arch[/variant]]&quot; (e.g., &quot;linux/amd64,linux/arm64/v8&quot;)</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-image/">docker-image</a>(1)</b></p>
