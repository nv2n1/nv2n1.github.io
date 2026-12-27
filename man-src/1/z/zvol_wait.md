---
title: "zvol_wait(1)"
name: "zvol_wait"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zvol_wait/"
description: "zvol_wait – wait for ZFS volume links to appear in /dev"
---

<p><code>zvol_wait</code> – wait for ZFS volume links to appear in /dev</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zvol_wait</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>When a ZFS pool is imported, the volumes within it will appear as block devices. As they're registered, <a href="/docs/linux/man/7-udev/">udev</a>(7) asynchronously creates symlinks under /dev/zvol using the volumes' names. <code>zvol_wait</code> will wait for all those symlinks to be created before exiting.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-udev/">udev</a>(7)</p>
