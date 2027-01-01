---
title: "tapset::scsi(3)"
name: "tapset-scsi"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-scsi/"
description: "tapset::scsi – systemtap scsi tapset"
---

<p>tapset::scsi – systemtap scsi tapset</p>
 <h2>DESCRIPTION</h2><p> This family of probe points is used to probe SCSI activities.</p>

<dl> 
<dt><b>scsi.ioentry</b></dt> 
<dd>Prepares a SCSI mid-layer request</dd>
<dd>See <i>probe::scsi.ioentry</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>scsi.iodispatching</b></dt> 
<dd>SCSI mid-layer dispatched low-level SCSI command</dd>
<dd>See <i>probe::scsi.iodispatching</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>scsi.iodone</b></dt> 
<dd>SCSI command completed by low level driver and enqueued into the done queue.</dd>
<dd>See <i>probe::scsi.iodone</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>scsi.iocompleted</b></dt> 
<dd>SCSI mid-layer running the completion processing for block device I/O requests</dd>
<dd>See <i>probe::scsi.iocompleted</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>scsi.ioexecute</b></dt> 
<dd>Create mid-layer SCSI request and wait for the result</dd>
<dd>See <i>probe::scsi.ioexecute</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>scsi.set_state</b></dt> 
<dd>Order SCSI device state change</dd>
<dd>See <i>probe::scsi.set_state</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>probe::scsi.ioentry</i>(3stap), <i>probe::scsi.iodispatching</i>(3stap), <i>probe::scsi.iodone</i>(3stap), <i>probe::scsi.iocompleted</i>(3stap), <i>probe::scsi.ioexecute</i>(3stap), <i>probe::scsi.set_state</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
