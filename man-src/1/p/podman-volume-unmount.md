---
title: "podman-volume-unmount(1)"
name: "podman-volume-unmount"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-volume-unmount/"
description: "podman-volume-unmount – Unmount a volume"
---

<p>podman-volume-unmount – Unmount a volume</p>
 <h2>SYNOPSIS</h2>
<p>podman volume unmount volume [...]</p><p>podman volume umount volume [...]</p><h2>DESCRIPTION</h2>
<p>Unmounts the specified volume, if there are no other containers using it.</p>

<p>Volume storage increments a mount counter each time a volume is mounted. When a volume is unmounted, the mount counter is decremented, and the volume's filesystem is physically unmounted only when the mount counter reaches zero indicating no other processes are using the mount.</p>
 <h2>EXAMPLE</h2>
<p>Unmount volume with a given ID:</p>

<pre>podman volume unmount volumeID
</pre>

<p>Unmount multiple volumes with given IDs:</p>

<pre>podman volume unmount volumeID1 volumeID2 volumeID3
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-volume(1)</b>, <b>podman-volume-mount(1)</b></p>
