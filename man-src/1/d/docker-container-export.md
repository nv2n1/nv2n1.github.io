---

title: "docker-container-export(1)"
name: "docker-container-export"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-container-export/"
description: "docker-container-export – Export a container's filesystem as a tar archive"
---

<p>docker-container-export – Export a container's filesystem as a tar archive</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker container export [OPTIONS] CONTAINER</code></pre><h2>DESCRIPTION</h2>
<p>Export the contents of a container's filesystem using the full or shortened container ID or container name. The output is exported to STDOUT and can be redirected to a tar file.</p>

<p>Stream to a file instead of STDOUT by using <b>-o</b>.</p>

 <h2>EXAMPLES</h2>
<p>Export the contents of the container called angry_bell to a tar file called angry_bell.tar:</p>

<pre>$ docker export angry_bell &gt; angry_bell.tar
$ docker export --output=angry_bell-latest.tar angry_bell
$ ls -sh angry_bell.tar
321M angry_bell.tar
$ ls -sh angry_bell-latest.tar
321M angry_bell-latest.tar
</pre>

 <h2>See also</h2>
<p><b><a href="/docs/linux/man/1-docker-import/">docker-import</a>(1)</b> to create an empty filesystem image and import the contents of the tarball into it, then optionally tag it.</p>

 <h2>OPTIONS</h2>
<p><b>-o</b>, <b>--output</b>=&quot;&quot; 	Write to a file, instead of STDOUT</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-container/">docker-container</a>(1)</b></p>
