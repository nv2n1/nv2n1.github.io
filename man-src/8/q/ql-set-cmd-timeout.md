---
title: "ql-set-cmd-timeout(8)"
name: "ql-set-cmd-timeout"
section: "8"
letter: "q"
url: "/docs/linux/man/8-ql-set-cmd-timeout/"
description: "ql-set-cmd-timeout – set the timeout on the devices connected to the QLogic FC HBA."
---

<p>ql-set-cmd-timeout – set the timeout on the devices connected to the QLogic FC HBA.</p> <h2>SYNOPSIS</h2>
<pre><code>ql-set-cmd-timeout [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>QLogic Linux Set Device Timeout Utility</p>
<p>This utility allows you to set the timeout on the devices connected to the QLogic FC HBA. This timeout value applies to the commands sent to the device. This can help when target devices take longer to execute a command, for example under heavy I/O. Setting a longer timeout reduces the chance of the Linux SCSI mid-layer driver aborting the tasks after a timeout.</p>
<dl> 
 
<dd>[DEFAULT]</dd> 
 
<dd>Display timeout of devices connected to all HOSTs</dd> 
 
<dd>[HOST]</dd> 
 
<dd>Display timeout of devices connected to HOST</dd> 
 
<dd>[HOST] [TARGET]</dd> 
 
<dd>Display timeout of devices connected to a TARGET on HOST</dd> 
 
<dd>[HOST] [TARGET] [TIMEOUT]</dd> 
 
<dd>To set timeout on devices connected to a TARGET on HOST</dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--help</b>, ?</dt> 
<dd>Prints this help message</dd> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>Use this option to use the menu driven program</dd>
</dl> <h2>SEE ALSO</h2>
<p>ql-dynamic-tgt-lun-disc(8), ql-lun-state-online(8), ql-hba-snapshot(8)</p>
