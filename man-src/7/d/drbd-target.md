---
title: "drbd@.target(7)"
name: "drbd-target"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drbd-target/"
description: "drbd@.target – System target unit indicating a configured (optionally: promotable) DRBD resource"
---

<p>drbd@.target – System target unit indicating a configured (optionally: promotable) DRBD resource</p> <h2>SYNOPSIS</h2>
<pre><code>drbd@.target</code></pre><h2>DESCRIPTION</h2>
<p>Usually you do not want to &quot;hardcode&quot; an unconditional promotion attempt of DRBD resources, because you usually cannot know a-priory whether this instance of DRBD will have access to good data (yet).</p>
<p>Typical setups are using a cluster manager like <b>pacemaker</b> or the less feature rich but also less complex <b>drbd-reactor</b> to coordinate promotion attempts and service starts.</p>
<p>But in situation where you &quot;know&quot; that you always want this node to promote and use DRBD and the peer(s) are never going to take over, but only used for &quot;DR&quot; purposes, then this target unit may be useful.</p>
<p>It is intended to be used as dependency of any mount or other use of the specific DRBD resource. The implicit dependency on <b>drbd@</b><i>RESNAME</i><b>.service</b> will configure DRBD, an optional <b>drbd-lvchange@</b><i>RESNAME</i><b>.service</b> can be used to attempt to activate the backend logical volumes first. The optional (but in this scenario necessary) <b>drbd-wait-promotable@</b><i>RESNAME</i><b>.service</b> is then used to wait for DRBD to connect to its peers and establish access to good data.</p>
 <h2>EXAMPLE</h2>
<p>Assuming you have a DRBD resource named <i>webdata</i>, its backing devices being LVM logical volumes, with an xfs on one volume showing up as <i>/dev/drbd0</i>, this should make your boot sequence successfully mount that drbd to <i>/mnt/point</i> (unless DRBD really finds no access to good data in time, or some peer is already primary):</p>

 <pre>systemctl enable drbd-lvchange@webdata.service
systemctl enable drbd-wait-promotable@webdata.service
echo &quot;/dev/drbdX /mnt/point xfs defaults,nofail,x-systemd.requires=drbd@webdata.target 0 0&quot; &gt;&gt; /etc/fstab</pre> 
 <h2>SEE ALSO</h2>
<p><b>drbd-reactor</b>(1), <b>drbd-reactor.promoter</b>(5)</p>
 <h2>AUTHORS</h2>
<p><b>LINBIT HA Solutions GmbH https://linbit.com</b></p>
