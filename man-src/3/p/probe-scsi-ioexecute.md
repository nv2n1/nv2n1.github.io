---
title: "probe::scsi.ioexecute(3)"
name: "probe-scsi-ioexecute"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-scsi-ioexecute/"
description: "probe::scsi.ioexecute – Create mid-layer SCSI request and wait for the result"
---

<p>probe::scsi.ioexecute – Create mid-layer SCSI request and wait for the result</p> <h2>SYNOPSIS</h2>
<pre><code>scsi.ioexecute </code></pre><h2>VALUES</h2>
<p><i>data_direction</i></p>
<p>The data_direction specifies whether this command is from/to the device.</p>
<p><i>channel</i></p>
<p>The channel number</p>
<p><i>device_state</i></p>
<p>The current state of the device</p>
<p><i>host_no</i></p>
<p>The host number</p>
<p><i>data_direction_str</i></p>
<p>Data direction, as a string</p>
<p><i>request_buffer</i></p>
<p>The data buffer address</p>
<p><i>lun</i></p>
<p>The lun number</p>
<p><i>device_state_str</i></p>
<p>The current state of the device, as a string</p>
<p><i>request_bufflen</i></p>
<p>The data buffer buffer length</p>
<p><i>timeout</i></p>
<p>Request timeout in seconds</p>
<p><i>retries</i></p>
<p>Number of times to retry request</p>
<p><i>dev_id</i></p>
<p>The scsi device id</p> <h2>SEE ALSO0</h2>
<p><i>tapset::scsi</i>(3stap)</p>
