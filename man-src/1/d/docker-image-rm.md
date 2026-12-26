---

title: "docker-image-rm(1)"
name: "docker-image-rm"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-image-rm/"
description: "docker-image-rm – Remove one or more images"
---

<p>docker-image-rm – Remove one or more images</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker image rm [OPTIONS] IMAGE [IMAGE...]</code></pre><h2>DESCRIPTION</h2>
<p>Removes (and un-tags) one or more images from the host node. If an image has multiple tags, using this command with the tag as a parameter only removes the tag. If the tag is the only one for the image, both the image and the tag are removed.</p>

<p>This does not remove images from a registry. You cannot remove an image of a running container unless you use the <b>-f</b> option. To see all images on a host use the <b>docker image ls</b> command.</p>

  <h2>Removing an image</h2>
<p>Here is an example of removing an image:</p>

<pre>docker image rm fedora/httpd
</pre>

 <h2>OPTIONS</h2>
<p><b>-f</b>, <b>--force</b>[=false] 	Force removal of the image</p>

<p><b>--no-prune</b>[=false] 	Do not delete untagged parents</p>

<p><b>--platform</b>=[] 	Remove only the given platform variant. Formatted as &quot;os[/arch[/variant]]&quot; (e.g., &quot;linux/amd64&quot;)</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-image/">docker-image</a>(1)</b></p>
