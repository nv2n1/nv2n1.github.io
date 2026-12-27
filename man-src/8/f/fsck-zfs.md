---
title: "fsck.zfs(8)"
name: "fsck-zfs"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fsck-zfs/"
description: "fsck.zfs – dummy ZFS filesystem checker"
---

<p><code>fsck.zfs</code> – dummy ZFS filesystem checker</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>fsck.zfs</code></td> <td>[<var>options</var>] <var>dataset</var>…</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>fsck.zfs</code> is a thin shell wrapper that at most checks the status of a dataset's container pool. It is installed by OpenZFS because some Linux distributions expect a fsck helper for all filesystems.</p>
<p>If more than one <var>dataset</var> is specified, each is checked in turn and the results binary-ored.</p> <h2>OPTIONS</h2>
<p>Ignored.</p> <h2>NOTES</h2>
<p>ZFS datasets are checked by running <code>zpool</code> <code>scrub</code> on the containing pool. An individual ZFS dataset is never checked independently of its pool, which is unlike a regular filesystem.</p>
<p>However, the <a href="/docs/linux/man/8-fsck/">fsck</a>(8) interface still allows it to communicate some errors: if the <var>dataset</var> is in a degraded pool, then <code>fsck.zfs</code> will return exit code <b>4</b> to indicate an uncorrected filesystem error.</p>
<p>Similarly, if the <var>dataset</var> is in a faulted pool and has a legacy /etc/fstab record, then <code>fsck.zfs</code> will return exit code <b>8</b> to indicate a fatal operational error.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-fstab/">fstab</a>(5), <a href="/docs/linux/man/8-fsck/">fsck</a>(8), zpool-scrub(8)</p>
