---

title: "docker-container-rm(1)"
name: "docker-container-rm"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-container-rm/"
description: "docker-container-rm – Remove one or more containers"
---

<p>docker-container-rm – Remove one or more containers</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker container rm [OPTIONS] CONTAINER [CONTAINER...]</code></pre><h2>DESCRIPTION</h2>
<p><b>docker container rm</b> will remove one or more containers from the host node. The container name or ID can be used. This does not remove images. You cannot remove a running container unless you use the <b>-f</b> option. To see all containers on a host use the <b>docker container ls -a</b> command.</p>

  <h2>Removing a container using its ID</h2>
<p>To remove a container using its ID, find either from a <b>docker ps -a</b> command, or use the ID returned from the <b>docker run</b> command, or retrieve it from a file used to store it using the <b>docker run --cidfile</b>:</p>

<pre>docker container rm abebf7571666
</pre>
 <h2>Removing a container using the container name</h2>
<p>The name of the container can be found using the <b>docker ps -a</b> command. The use that name as follows:</p>

<pre>docker container rm hopeful_morse
</pre>
 <h2>Removing a container and all associated volumes</h2>
<pre>$ docker container rm -v redis
redis
</pre>

<p>This command will remove the container and any volumes associated with it. Note that if a volume was specified with a name, it will not be removed.</p>

<pre>$ docker create -v awesome:/foo -v /bar --name hello redis
hello
$ docker container rm -v hello
</pre>

<p>In this example, the volume for <b>/foo</b> will remain in tact, but the volume for <b>/bar</b> will be removed. The same behavior holds for volumes inherited with <b>--volumes-from</b>.</p>

 <h2>OPTIONS</h2>
<p><b>-f</b>, <b>--force</b>[=false] 	Force the removal of a running container (uses SIGKILL)</p>

<p><b>-l</b>, <b>--link</b>[=false] 	Remove the specified link</p>

<p><b>-v</b>, <b>--volumes</b>[=false] 	Remove anonymous volumes associated with the container</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker-container/">docker-container</a>(1)</b></p>
