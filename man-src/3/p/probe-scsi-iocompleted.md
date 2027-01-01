---
title: "probe::scsi.iocompleted(3)"
name: "probe-scsi-iocompleted"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-scsi-iocompleted/"
description: "probe::scsi.iocompleted – SCSI mid-layer running the completion processing for block device I/O requests"
---

<p>probe::scsi.iocompleted – SCSI mid-layer running the completion processing for block device I/O requests</p> <h2>SYNOPSIS</h2>
<pre><code>scsi.iocompleted </code></pre><h2>VALUES</h2>
<p><i>req_addr</i></p>
<p>The current struct request pointer, as a number</p>
<p><i>host_no</i></p>
<p>The host number</p>
<p><i>goodbytes</i></p>
<p>The bytes completed</p>
<p><i>channel</i></p>
<p>The channel number</p>
<p><i>device_state</i></p>
<p>The current state of the device</p>
<p><i>device_state_str</i></p>
<p>The current state of the device, as a string</p>
<p><i>data_direction</i></p>
<p>The data_direction specifies whether this command is from/to the device</p>
<p><i>lun</i></p>
<p>The lun number</p>
<p><i>dev_id</i></p>
<p>The scsi device id</p>
<p><i>data_direction_str</i></p>
<p>Data direction, as a string</p> <h2>SEE ALSO0</h2>
<p><i>tapset::scsi</i>(3stap)</p>
