---
title: "fence_watchdog(8)"
name: "fence_watchdog"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fence_watchdog/"
description: "fence_watchdog – Part of the Pacemaker cluster resource manager"
---

<p>fence_watchdog – Part of the Pacemaker cluster resource manager</p> <h2>DESCRIPTION</h2>
<p>fence_watchdog just provides meta-data - actual fencing is done by the pacemaker internal watchdog agent.</p> <h3>Usage:</h3>
<dl> 
 
<dd>fence_watchdog [options]</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b>, <b>--action</b>=<i>[action]</i></dt> 
<dd>Action: metadata</dd> 
<dt><b>-N</b>, <b>--nodename</b></dt> 
<dd>Node name of fence target (ignored)</dd> 
<dt><b>-n</b>, <b>--plug</b>=<i>[id]</i></dt> 
<dd>Physical plug number on device (ignored)</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version information and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display this help and exit</dd>
</dl>
