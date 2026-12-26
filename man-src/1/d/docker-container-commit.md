---

title: "docker-container-commit(1)"
name: "docker-container-commit"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-container-commit/"
description: "docker-container-commit – Create a new image from a container's changes"
---

<p>docker-container-commit – Create a new image from a container's changes</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker container commit [OPTIONS] CONTAINER [REPOSITORY[:TAG]]</code></pre><h2>DESCRIPTION</h2>
<p>Create a new image from an existing container specified by name or container ID. The new image will contain the contents of the container filesystem, <i>excluding</i> any data volumes. Refer to <b><a href="/docs/linux/man/1-docker-tag/">docker-tag</a>(1)</b> for more information about valid image and tag names.</p>

<p>While the <b>docker commit</b> command is a convenient way of extending an existing image, you should prefer the use of a Dockerfile and <b>docker</b> <b>build</b> for generating images that you intend to share with other people.</p>

  <h2>Creating a new image from an existing container</h2>
<p>An existing Fedora based container has had Apache installed while running in interactive mode with the bash shell. Apache is also running. To create a new image run <b>docker ps</b> to find the container's ID and then run:</p>

<pre>$ docker commit -m=&quot;Added Apache to Fedora base image&quot; \
  -a=&quot;A D Ministrator&quot; 98bd7fc99854 fedora/fedora_httpd:20
</pre>

<p>Note that only a-z0-9-_. are allowed when naming images from an existing container.</p>
 <h2>Apply specified Dockerfile instructions while committing the image</h2>
<p>If an existing container was created without the DEBUG environment variable set to &quot;true&quot;, you can create a new image based on that container by first getting the container's ID with <b>docker ps</b> and then running:</p>

<pre>$ docker container commit -c=&quot;ENV DEBUG=true&quot; 98bd7fc99854 debug-image
</pre>

 <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--author</b>=&quot;&quot; 	Author (e.g., &quot;John Hannibal Smith hannibal@a-team.com ⟨mailto:hannibal@a-team.com⟩&quot;)</p>

<p><b>-c</b>, <b>--change</b>= 	Apply Dockerfile instruction to the created image</p>

<p><b>-m</b>, <b>--message</b>=&quot;&quot; 	Commit message</p>

<p><b>--no-pause</b>[=false] 	Disable pausing container during commit</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-container/">docker-container</a>(1)</b></p>
