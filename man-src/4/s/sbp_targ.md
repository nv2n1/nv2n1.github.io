---
title: "sbp_targ(4)"
name: "sbp_targ"
section: "4"
letter: "s"
url: "/docs/linux/man/4-sbp_targ/"
description: "sbp_targ – Serial Bus Protocol 2 (SBP-2) Target Mode devices driver"
---

<p><code>sbp_targ</code> – Serial Bus Protocol 2 (SBP-2) Target Mode devices driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device sbp_targ device firewire device scbus device targ</p><p>Alternatively, to load the driver as a module at boot time, place the following lines in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>firewire_load="YES"
cam_load="YES"
sbp_targ_load"YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>sbp_targ</code> driver provides support for SBP-2 target mode. This driver is supposed to work with cam(4), targ(4) and firewire(4). You also need to use scsi_target(8), which can be found in /usr/share/examples/scsi_target, to provide actual devices.</p> <h2>EXAMPLES</h2> <pre># mdconfig -a -t malloc -s 10m
md0
# scsi_target 0:0:0 /dev/md0
(Assuming sbp_targ0 on scbus0)</pre> <h2>SEE ALSO</h2>
<p>cam(4), firewire(4), targ(4), camcontrol(8), fwcontrol(8), kldload(8), scsi_target(8)</p> <h2>AUTHORS</h2>
<p>The <code>sbp_targ</code> driver was written by Hidetoshi Shimokawa.</p> <h2>BUGS</h2>
<p>This driver is currently under development. It does not work correctly in multi-initiator environments or after the bus topology has been changed.</p>
