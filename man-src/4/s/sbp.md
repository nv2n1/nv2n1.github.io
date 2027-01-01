---
title: "sbp(4)"
name: "sbp"
section: "4"
letter: "s"
url: "/docs/linux/man/4-sbp/"
description: "sbp – Serial Bus Protocol 2 (SBP-2) Mass Storage Devices driver"
---

<p><code>sbp</code> – Serial Bus Protocol 2 (SBP-2) Mass Storage Devices driver</p> <h2>SYNOPSIS</h2>
<p>kldload firewire kldload cam kldload sbp</p><p>or</p><p>device sbp device firewire device scbus device da device cd device pass</p><h2>DESCRIPTION</h2>
<p>The <code>sbp</code> driver provides support for SBP-2 devices that attach to the FireWire (IEEE 1394) port. It should work with SBP-2 devices which the CAM layer supports, for example, HDDs, CDROM drives and DVD drives.</p>
<p>Some users familiar with umass(4) might wonder why the device is not detached at the CAM layer when the device is unplugged. It is detached only if the device has not been plugged again during several bus resets. This is for preventing to detach an active file system even when the device cannot be probed correctly for some reason after a bus reset or when the device is temporary disconnected because the user changes the bus topology. If you want to force to detach the device, run “<code>fwcontrol</code> <code>-r</code>” several times or set hw.firewire.hold_count=0 by <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8).</p>
<p>Some (broken) HDDs do not work well with tagged queuing. If you have problems with such drives, try “<code>camcontrol [device id] tags -N 1</code>” to disable tagged queuing.</p> <h2>SEE ALSO</h2>
<p>cam(4), firewire(4), camcontrol(8), fwcontrol(8), kldload(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>AUTHORS</h2>
<p>The <code>sbp</code> driver was written by Katsushi Kobayashi and Hidetoshi Shimokawa.</p>
<p>This manual page was written by Katsushi Kobayashi.</p>
