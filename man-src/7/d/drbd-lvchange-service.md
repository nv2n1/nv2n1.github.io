---
title: "drbd-lvchange@.service(7)"
name: "drbd-lvchange-service"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drbd-lvchange-service/"
description: "drbd-lvchange@.service – System unit to (de)activate backing LVM2 LVs for a specific DRBD resource"
---

<p>drbd-lvchange@.service – System unit to (de)activate backing LVM2 LVs for a specific DRBD resource</p> <h2>SYNOPSIS</h2>
<pre><code>drbd-lvchange@RESNAME.service</code></pre><h2>DESCRIPTION</h2>
<p>If you try to start (configure) a DRBD using the <b>drbd@</b><i>RESNAME</i><b>.service</b>, chances are that this fails because at the time its backing block devices are not (yet) available.</p>
<p>If you know those backing devices are LVM2 LVs, enable this optional service, to add an explicit dependency on those LVs and try to activate them first. It will also de-activate them on stop.</p>
<p>systemctl enable drbd-lvchange@RESNAME.service</p>
 <h2>SEE ALSO</h2>
<p><b>drbd@.service</b>(7), <b>drbd@.target</b>(7), <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8), <b><a href="/docs/linux/man/8-lvchange/">lvchange</a></b>(8)</p>
 <h2>AUTHORS</h2>
<p><b>LINBIT HA Solutions GmbH https://linbit.com</b></p>
