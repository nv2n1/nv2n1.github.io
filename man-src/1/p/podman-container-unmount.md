---
title: "podman-container-unmount(1)"
name: "podman-container-unmount"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-container-unmount/"
description: "podman-unmount – Unmount a working container's root filesystem"
---

<p>podman-unmount – Unmount a working container's root filesystem</p>
 <h2>SYNOPSIS</h2>
<p>podman unmount [options] container [...]</p><p>podman umount [options] container [...]</p><p>podman container unmount [options] container [...]</p><p>podman container umount [options] container [...]</p><h2>DESCRIPTION</h2>
<p>Unmounts the specified containers' root file system, if no other processes are using it.</p>

<p>Container storage increments a mount counter each time a container is mounted. When a container is unmounted, the mount counter is decremented, and the container's root filesystem is physically unmounted only when the mount counter reaches zero indicating no other processes are using the mount. An unmount can be forced with the --force flag.</p>

<p>Note: Podman can be used to unmount Podman containers as well as external containers. External containers are containers created in container/storage by other tools like Buildah and CRI-O.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>All of the currently mounted containers are unmounted.</p>
 <h3><b>--force</b>, <b>-f</b></h3>
<p>Force the unmounting of specified containers' root file system, even if other processes have mounted it.</p>

<p>Note: Other processes can fail if the mount point they are using is removed without their knowledge.</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Instead of providing the container name or ID, use the last created container. Note: the last started container can be from other users of Podman on the host machine. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h2>EXAMPLE</h2>
<p>Unmount container with a given ID:</p>

<pre>podman container unmount containerID
</pre>

<p>Unmount multiple containers with given IDs:</p>

<pre>podman unmount containerID1 containerID2 containerID3
</pre>

<p>Unmount all containers:</p>

<pre>podman unmount --all
</pre>

<p>Force umount container with given ID:</p>

<pre>podman umount --force containerID
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-mount(1)</b>, <b>podman-image-mount(1)</b></p>
