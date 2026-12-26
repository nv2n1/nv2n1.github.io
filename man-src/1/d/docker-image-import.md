---

title: "docker-image-import(1)"
name: "docker-image-import"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-image-import/"
description: "docker-image-import – Import the contents from a tarball to create a filesystem image"
---

<p>docker-image-import – Import the contents from a tarball to create a filesystem image</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker image import [OPTIONS] file|URL|- [REPOSITORY[:TAG]]</code></pre><h2>DESCRIPTION</h2>
<p>Create a new filesystem image from the contents of a tarball (<b>.tar</b>, <b>.tar.gz</b>, <b>.tgz</b>, <b>.bzip</b>, <b>.tar.xz</b>, <b>.txz</b>) into it, then optionally tag it.</p>

  <h2>Import from a remote location</h2>
<pre># docker image import http://example.com/exampleimage.tgz example/imagerepo
</pre>
 <h2>Import from a local file</h2>
<p>Import to docker via pipe and stdin:</p>

<pre># cat exampleimage.tgz | docker image import - example/imagelocal
</pre>

<p>Import with a commit message.</p>

<pre># cat exampleimage.tgz | docker image import --message &quot;New image imported from tarball&quot; - exampleimagelocal:new
</pre>

<p>Import to a Docker image from a local file.</p>

<pre># docker image import /path/to/exampleimage.tgz 
</pre>
 <h2>Import from a local file and tag</h2>
<p>Import to docker via pipe and stdin:</p>

<pre># cat exampleimageV2.tgz | docker image import - example/imagelocal:V-2.0
</pre>
 <h2>Import from a local directory</h2>
<pre># tar -c . | docker image import - exampleimagedir
</pre>
 <h2>Apply specified Dockerfile instructions while importing the image</h2>
<p>This example sets the docker image ENV variable DEBUG to true by default.</p>

<pre># tar -c . | docker image import -c=&quot;ENV DEBUG=true&quot; - exampleimagedir
</pre>
 <h2>When the daemon supports multiple operating systems</h2>
<p>If the daemon supports multiple operating systems, and the image being imported does not match the default operating system, it may be necessary to add <b>--platform</b>. This would be necessary when importing a Linux image into a Windows daemon.</p>

<pre># docker image import --platform=linux .\linuximage.tar
</pre>

 <h2>See also</h2>
<p><b><a href="/docs/linux/man/1-docker-export/">docker-export</a>(1)</b> to export the contents of a filesystem as a tar archive to STDOUT.</p>

 <h2>OPTIONS</h2>
<p><b>-c</b>, <b>--change</b>= 	Apply Dockerfile instruction to the created image</p>

<p><b>-m</b>, <b>--message</b>=&quot;&quot; 	Set commit message for imported image</p>

<p><b>--platform</b>=&quot;&quot; 	Set platform if server is multi-platform capable</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-image/">docker-image</a>(1)</b></p>
