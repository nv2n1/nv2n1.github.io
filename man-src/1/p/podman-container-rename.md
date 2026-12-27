---
title: "podman-container-rename(1)"
name: "podman-container-rename"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-container-rename/"
description: "podman-rename – Rename an existing container"
---

<p>podman-rename – Rename an existing container</p>
 <h2>SYNOPSIS</h2>
<p>podman rename container newname</p><p>podman container rename container newname</p><h2>DESCRIPTION</h2>
<p>Rename changes the name of an existing container. The old name is freed, and is available for use. This command can be run on containers in any state. However, running containers may not fully receive the effects until they are restarted - for example, a running container may still use the old name in its logs. At present, only containers are supported; pods and volumes cannot be renamed.</p>
  <h2>EXAMPLES</h2>
<p>Rename container with a given name.</p>

<pre>$ podman rename oldContainer aNewName
</pre>

<p>Rename container with a given ID.</p>

<pre>$ podman rename 717716c00a6b testcontainer
</pre>

<p>Create an alias for container with a given ID.</p>

<pre>$ podman container rename 6e7514b47180 databaseCtr
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b></p>
