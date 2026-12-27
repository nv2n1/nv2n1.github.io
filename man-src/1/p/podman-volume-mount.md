---
title: "podman-volume-mount(1)"
name: "podman-volume-mount"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-volume-mount/"
description: "podman-volume-mount – Mount a volume filesystem"
---

<p>podman-volume-mount – Mount a volume filesystem</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman volume mount [volume ...]</code></pre><h2>DESCRIPTION</h2>
<p>Mounts the specified volumes' file system in a location which can be accessed from the host, and returns its location.</p>

<p>Rootless mode only supports mounting file volumes unless Podman is run within the user namespace via the <b>podman unshare</b> command. All other volume types fail to mount.</p>
 <h2>RETURN VALUE</h2>
<p>The location of the mounted file system. On error an empty string and errno is returned.</p>
 <h2>EXAMPLE</h2>
<p>Mount specified volume. As Root:</p>

<pre># podman volume mount foo
/home/dwalsh/.local/share/containers/storage/volumes/foo/_data
</pre>

<p>In rootless mode, volume mounting only works after executing the podman unshare command to enter the user namespace.</p>

<pre>$ podman unshare
# podman volume mount foo
/home/dwalsh/.local/share/containers/storage/volumes/foo/_data
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-volume(1)</b>, <b>podman-volume-unmount(1)</b>, <b>podman-unshare(1)</b>, <b><a href="/docs/linux/man/8-mount/">mount</a>(8)</b></p>
