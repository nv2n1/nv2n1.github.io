---
title: "podman-image-unmount(1)"
name: "podman-image-unmount"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-image-unmount/"
description: "podman-image-unmount – Unmount an image's root filesystem"
---

<p>podman-image-unmount – Unmount an image's root filesystem</p>
 <h2>SYNOPSIS</h2>
<p>podman image unmount [options] image [...]</p><p>podman image umount [options] image [...]</p><h2>DESCRIPTION</h2>
<p>Unmounts the specified images' root file system, if no other processes are using it.</p>

<p>Image storage increments a mount counter each time an image is mounted. When an image is unmounted, the mount counter is decremented, and the image's root filesystem is physically unmounted only when the mount counter reaches zero indicating no other processes are using the mount. An unmount can be forced with the --force flag.</p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>All of the currently mounted images are unmounted.</p>
 <h3><b>--force</b>, <b>-f</b></h3>
<p>Force the unmounting of specified images' root file system, even if other processes have mounted it.</p>

<p>Note: Other processes using the file system can fail if the mount point is removed without their knowledge.</p>
 <h2>EXAMPLE</h2>
<p>Unmount image with a given ID:</p>

<pre>podman image unmount imageID
</pre>

<p>Unmount multiple images with given IDs:</p>

<pre>podman image unmount imageID1 imageID2 imageID3
</pre>

<p>Unmount all images:</p>

<pre>podman image unmount --all
</pre>

<p>Force unmount image with a given ID:</p>

<pre>podman image unmount --force imageID
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-image-mount(1)</b>, <b>podman-mount(1)</b></p>
