---
title: "podman-container-mount(1)"
name: "podman-container-mount"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-container-mount/"
description: "podman-mount – Mount a working container's root filesystem"
---

<p>podman-mount – Mount a working container's root filesystem</p>
 <h2>SYNOPSIS</h2>
<p>podman mount [options] [container ...]</p><p>podman container mount [options] [container ...]</p><h2>DESCRIPTION</h2>
<p>Mounts the specified containers' root file system in a location which can be accessed from the host, and returns its location.</p>

<p>Podman lists all of the currently mounted containers, including external containers, when the command is executed without any arguments. External containers are containers in container/storage by tools other than Podman. For example Buildah and CRI-O.</p>

<p>Rootless mode only supports mounting VFS driver, unless Podman is run within the user namespace via the <b>podman unshare</b> command. All other storage drivers fails to mount.</p>
 <h2>RETURN VALUE</h2>
<p>The location of the mounted file system. On error an empty string and errno is returned.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Mount all podman containers. (External containers are not mounted)</p>
 <h3><b>--format</b>=<i>format</i></h3>
<p>Print the mounted containers in specified format (json).</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the container name or ID, use the last created container. Note: the last started container can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--no-trunc</b></h3>
<p>Do not truncate the output (default <i>false</i>).</p>
 <h2>EXAMPLES</h2>
<p>In rootful mode, Mount specified container.</p>

<pre># podman mount c831414b10a3
/var/lib/containers/storage/overlay/f3ac502d97b5681989dff84dfedc8354239bcecbdc2692f9a639f4e080a02364/merged
</pre>

<p>In rootless mode, container mounting only works from inside the user namespace.</p>

<pre>$ podman unshare
# podman mount affectionate_mcnulty
/home/dwalsh/.local/share/containers/storage/overlay/4218326b9a80619aef005ff95067f76687ad975ce101c176598fb416f6186906/merged
</pre>

<p>List the currently mounted containers:</p>

<pre>podman mount
c831414b10a3 /var/lib/containers/storage/overlay/f3ac502d97b5681989dff84dfedc8354239bcecbdc2692f9a639f4e080a02364/merged
a7060253093b /var/lib/containers/storage/overlay/0ff7d7ca68bed1ace424f9df154d2dd7b5a125c19d887f17653cbcd5b6e30ba1/merged
</pre>

<p>Mount multiple containers:</p>

<pre>podman mount c831414b10a3 a7060253093b
/var/lib/containers/storage/overlay/f3ac502d97b5681989dff84dfedc8354239bcecbdc2692f9a639f4e080a02364/merged
/var/lib/containers/storage/overlay/0ff7d7ca68bed1ace424f9df154d2dd7b5a125c19d887f17653cbcd5b6e30ba1/merged
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-unmount(1)</b>, <b>podman-unshare(1)</b>, <b><a href="/docs/linux/man/8-mount/">mount</a>(8)</b></p>
