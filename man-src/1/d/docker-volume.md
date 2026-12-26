---

title: "docker-volume(1)"
name: "docker-volume"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-volume/"
description: "docker-volume – Manage volumes"
---

<p>docker-volume – Manage volumes</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker volume COMMAND</code></pre><h2>DESCRIPTION</h2>
<p>The <b>docker volume</b> command has subcommands for managing data volumes. A data volume is a specially-designated directory that bypasses storage driver management.</p>

<p>Data volumes persist data independent of a container's life cycle. When you delete a container, the Docker daemon does not delete any data volumes. You can share volumes across multiple containers. Moreover, you can share data volumes with other computing resources in your system.</p>

<p>To see help for a subcommand, use:</p>

<pre>docker volume COMMAND --help
</pre>

<p>For full details on using docker volume visit Docker's online documentation.</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker/">docker</a>(1)</b>, <b><a href="/docs/linux/man/1-docker-volume-create/">docker-volume-create</a>(1)</b>, <b><a href="/docs/linux/man/1-docker-volume-inspect/">docker-volume-inspect</a>(1)</b>, <b><a href="/docs/linux/man/1-docker-volume-ls/">docker-volume-ls</a>(1)</b>, <b><a href="/docs/linux/man/1-docker-volume-prune/">docker-volume-prune</a>(1)</b>, <b><a href="/docs/linux/man/1-docker-volume-rm/">docker-volume-rm</a>(1)</b>, <b>docker-volume-update(1)</b></p>
