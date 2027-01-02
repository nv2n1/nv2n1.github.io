---
title: "drbd-wait-promotable@.service(7)"
name: "drbd-wait-promotable-service"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drbd-wait-promotable-service/"
description: "drbd-wait-promotable@.service – Wait for DRBD to become promotable"
---

<p>drbd-wait-promotable@.service – Wait for DRBD to become promotable</p> <h2>SYNOPSIS</h2>
<pre><code>drbd-wait-promotable@RESNAME.service - Wait for DRBD to become promotable</code></pre><h2>DESCRIPTION</h2>
<p>Usually you do not want to &quot;hardcode&quot; an unconditional promotion attempt of DRBD resources, because you usually cannot know a-priory whether this instance of DRBD will have access to good data (yet).</p>
<p>If you try to promote (mount, use) DRBD before it can be certain to have access to good data, the attempt will fail in various ways, typically claiming &quot;wrong medium type&quot;, &quot;need access to good data&quot;.</p>
<p>This unit will wait for the DRBD internal state to indicate that it has access to good data. It does <b>not</b> monitor the state further, so this is good enough only to avoid trying to mount &quot;too early&quot; if you hard-code the mount attempt into your boot sequence, for example using an <i>fstab</i> entry or similar.</p>
<p>To monitor and react to DRBD state changes, use <b>drbd-reactor</b> or a cluster manager like <b>pacemaker</b>.</p>
<p>If you systemctl enable this unit, it will be required by <b>drbd@.target</b>, so anything depending on that target, for example an fstab entry, will implicitly wait until this DRBD indicated it was &quot;healthy enough&quot; to be used.</p>
<p>It can still timeout, in which case systemd sees this as a start failure, and starting of any dependencies (e.g. the mount) won’t be attempted at this point.</p>
 <h2>SEE ALSO</h2>
<p><b>drbd@.service</b>(7), <b>drbd@.target</b>(7), <b>drbd-lvchange@.service</b>(7)</p>
 <h2>AUTHORS</h2>
<p><b>LINBIT HA Solutions GmbH https://linbit.com</b></p>
