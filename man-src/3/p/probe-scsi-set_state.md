---
title: "probe::scsi.set_state(3)"
name: "probe-scsi-set_state"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-scsi-set_state/"
description: "probe::scsi.set_state – Order SCSI device state change"
---

<p>probe::scsi.set_state – Order SCSI device state change</p> <h2>SYNOPSIS</h2>
<pre><code>scsi.set_state </code></pre><h2>VALUES</h2>
<p><i>state_str</i></p>
<p>The new state of the device, as a string</p>
<p><i>lun</i></p>
<p>The lun number</p>
<p><i>channel</i></p>
<p>The channel number</p>
<p><i>host_no</i></p>
<p>The host number</p>
<p><i>old_state</i></p>
<p>The current state of the device</p>
<p><i>old_state_str</i></p>
<p>The current state of the device, as a string</p>
<p><i>state</i></p>
<p>The new state of the device</p>
<p><i>dev_id</i></p>
<p>The scsi device id</p> <h2>SEE ALSO0</h2>
<p><i>tapset::scsi</i>(3stap)</p>
