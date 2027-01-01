---
title: "probe::scsi.iodone(3)"
name: "probe-scsi-iodone"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-scsi-iodone/"
description: "probe::scsi.iodone – SCSI command completed by low level driver and enqueued into the done queue."
---

<p>probe::scsi.iodone – SCSI command completed by low level driver and enqueued into the done queue.</p> <h2>SYNOPSIS</h2>
<pre><code>scsi.iodone </code></pre><h2>VALUES</h2>
<p><i>data_direction</i></p>
<p>The data_direction specifies whether this command is from/to the device.</p>
<p><i>device_state</i></p>
<p>The current state of the device</p>
<p><i>channel</i></p>
<p>The channel number</p>
<p><i>device_state_str</i></p>
<p>The current state of the device, as a string</p>
<p><i>host_no</i></p>
<p>The host number</p>
<p><i>scsi_timer_pending</i></p>
<p>1 if a timer is pending on this request</p>
<p><i>req_addr</i></p>
<p>The current struct request pointer, as a number</p>
<p><i>data_direction_str</i></p>
<p>Data direction, as a string</p>
<p><i>dev_id</i></p>
<p>The scsi device id</p>
<p><i>lun</i></p>
<p>The lun number</p> <h2>SEE ALSO0</h2>
<p><i>tapset::scsi</i>(3stap)</p>
