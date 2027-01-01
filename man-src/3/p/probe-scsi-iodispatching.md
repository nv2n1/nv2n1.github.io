---
title: "probe::scsi.iodispatching(3)"
name: "probe-scsi-iodispatching"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-scsi-iodispatching/"
description: "probe::scsi.iodispatching – SCSI mid-layer dispatched low-level SCSI command"
---

<p>probe::scsi.iodispatching – SCSI mid-layer dispatched low-level SCSI command</p> <h2>SYNOPSIS</h2>
<pre><code>scsi.iodispatching </code></pre><h2>VALUES</h2>
<p><i>request_buffer</i></p>
<p>The request buffer address</p>
<p><i>lun</i></p>
<p>The lun number</p>
<p><i>dev_id</i></p>
<p>The scsi device id</p>
<p><i>data_direction_str</i></p>
<p>Data direction, as a string</p>
<p><i>req_addr</i></p>
<p>The current struct request pointer, as a number</p>
<p><i>host_no</i></p>
<p>The host number</p>
<p><i>request_bufflen</i></p>
<p>The request buffer length</p>
<p><i>channel</i></p>
<p>The channel number</p>
<p><i>device_state</i></p>
<p>The current state of the device</p>
<p><i>device_state_str</i></p>
<p>The current state of the device, as a string</p>
<p><i>data_direction</i></p>
<p>The data_direction specifies whether this command is from/to the device 0 (DMA_BIDIRECTIONAL), 1 (DMA_TO_DEVICE), 2 (DMA_FROM_DEVICE), 3 (DMA_NONE)</p> <h2>SEE ALSO0</h2>
<p><i>tapset::scsi</i>(3stap)</p>
