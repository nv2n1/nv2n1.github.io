---
title: "drbd-promote@.service(7)"
name: "drbd-promote-service"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drbd-promote-service/"
description: "drbd-promote@.service – System unit to promote a specific DRBD resource"
---

<p>drbd-promote@.service – System unit to promote a specific DRBD resource</p> <h2>SYNOPSIS</h2>
<pre><code>drbd-promote@RESNAME.service</code></pre><h2>DESCRIPTION</h2>
<p>Usually you do not want to &quot;hardcode&quot; an unconditional promotion attempt of DRBD resources, because you usually cannot know a-priory whether this instance of DRBD will have access to good data (yet).</p>
<p>So this is intended to be used for conditional promotion, for example using <b>drbd-reactor</b> to monitor DRBD internal states and react on specific state changes to try and bring up the <b>drbd-services@</b><i>RESNAME</i><b>.target</b>, starting with this unit and following the dependency chain of services as specified in the corresponding <b>drbd-reactor</b> <b>promoter</b> plugin configuration.</p>
<p>You typically should not use this unit directly.</p>
 <h2>SEE ALSO</h2>
<p><b>drbd-reactor</b>(1) <b>drbd-reactor.promoter</b>(5)</p>
 <h2>AUTHORS</h2>
<p><b>LINBIT HA Solutions GmbH https://linbit.com</b></p>
