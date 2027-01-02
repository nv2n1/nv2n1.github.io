---
title: "drbd.service(7)"
name: "drbd-service"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drbd-service/"
description: "drbd.service – System unit to configure \"all\" DRBD resources"
---

<p>drbd.service – System unit to configure &quot;all&quot; DRBD resources</p> <h2>SYNOPSIS</h2>
<pre><code>drbd.service</code></pre><h2>DESCRIPTION</h2>
<p>Do not confuse this with the templated, resource specific <b>drbd@</b><i>RESNAME</i><b>.service</b>.</p>
<p>This unit is basically a wrapper for the old style init script that will attempt to configure all DRBD resources as defined in the global configuration files.</p>
<p>It can not be parameterized, and there is no useful way to wait for any or all DRBD resources to become &quot;ready&quot;.</p>
<p>You should usually disable this unit.</p>
<p>If you use a cluster manager like <b>pacemaker</b>, that should bring up the DRBD resources instead, and via the DRBD ocf resource agent integration also notices when DRBD is &quot;ready&quot; to be used.</p>
<p>If you use <b>LINSTOR</b> and/or <b>drbd-reactor</b>, LINSTOR will bring up the resources, and <b>drbd-reactor</b> will attempt to bring up the services once DRBD becomes ready.</p>
<p>If you want to &quot;hardcode&quot; a promotion/mount attempt of specific DRBD resources into your boot sequence, you should be using <b>drbd@</b><i>RESNAME</i><b>.target</b> (see there) and <b>drbd-wait-promotable@</b><i>RESNAME</i><b>.service</b>, implicitly <b>drbd</b><i>RESNAME</i><b>.service</b>, and maybe optionally <b>drbd-lvchange@</b><i>RESNAME</i><b>.service</b>.</p>
<p>If you think you want to enable this unit, you probably still should disable this unit, as this unit may not do what you think it does, and there likely are better ways to do what you expected this unit to do.</p>
 <h2>SEE ALSO</h2>
<p><b>drbd-reactor</b>(1), <b>drbd-reactor.promoter</b>(5), <b>drbd@.target</b>(7)</p>
 <h2>AUTHORS</h2>
<p><b>LINBIT HA Solutions GmbH https://linbit.com</b></p>
