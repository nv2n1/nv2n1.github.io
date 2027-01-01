---
title: "probe::scsi.ioentry(3)"
name: "probe-scsi-ioentry"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-scsi-ioentry/"
description: "probe::scsi.ioentry – Prepares a SCSI mid-layer request"
---

<p>probe::scsi.ioentry – Prepares a SCSI mid-layer request</p> <h2>SYNOPSIS</h2>
<pre><code>scsi.ioentry </code></pre><h2>VALUES</h2>
<p><i>disk_major</i></p>
<p>The major number of the disk (-1 if no information)</p>
<p><i>req_addr</i></p>
<p>The current struct request pointer, as a number</p>
<p><i>disk_minor</i></p>
<p>The minor number of the disk (-1 if no information)</p>
<p><i>device_state</i></p>
<p>The current state of the device</p>
<p><i>device_state_str</i></p>
<p>The current state of the device, as a string</p> <h2>SEE ALSO0</h2>
<p><i>tapset::scsi</i>(3stap)</p>
