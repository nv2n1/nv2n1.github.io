---
title: "ql-lun-state-online(8)"
name: "ql-lun-state-online"
section: "8"
letter: "q"
url: "/docs/linux/man/8-ql-lun-state-online/"
description: "ql-lun-state-online – scans for all offline LUNs and enables them."
---

<p>ql-lun-state-online – scans for all offline LUNs and enables them.</p> <h2>SYNOPSIS</h2>
<pre><code>ql-lun-state-online [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>QLogic Linux LUN STATE Change Utility</p>
<p>This utility allows you to change the state of LUNs connected to a QLogic HBA from offline to online/running. The SCSI mid-layer may change a device's state to offline when it does not receive a response from the device. Once these devices are offline, the SCSI mid-layer ignores them</p>
<p>OPTIONS :</p>
<dl> 
 
<dd>HOST NUMBER/S</dd> 
 
<dd>The QLogic LUN STATE change utility scans for all offline LUNs on the Specified HOSTS and enables them</dd>
</dl>
<p><b>-a</b>, <b>--all</b></p>
<dl> 
 
<dd>The QLogic LUN STATE change utility enables all disabled LUNS</dd>
</dl>
<p><b>-i</b>, <b>--interactive</b></p>
<dl> 
 
<dd>Use this option to use the menu driven program</dd>
</dl>
<p><b>-h</b>, <b>--help</b>, ?</p>
<dl> 
 
<dd>Prints this help message</dd>
</dl> <h2>SEE ALSO</h2>
<p>ql-dynamic-tgt-lun-disc(8), ql-hba-snapshot(8), ql-set-cmd-timeout(8)</p>
