---
title: "drbd-services@.target(7)"
name: "drbd-services-target"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drbd-services-target/"
description: "drbd-services@.target – System target unit to group services depending on a specific DRBD resource"
---

<p>drbd-services@.target – System target unit to group services depending on a specific DRBD resource</p> <h2>SYNOPSIS</h2>
<pre><code>drbd-services@RESNAME.target</code></pre><h2>DESCRIPTION</h2>
<p>This target is intended to be used by <b>drbd-reactor</b> as a &quot;handle&quot; for the services depending on the specific DRBD resource <i>RESNAME</i>. See <b>drbd-reactor</b> for how the dependency chain of services is meant to be defined and parameterized.</p>
 <h2>SEE ALSO</h2>
<p><b>drbd-reactor</b>(1), <b>drbd-reactor.promoter</b>(5)</p>
 <h2>AUTHORS</h2>
<p><b>LINBIT HA Solutions GmbH https://linbit.com</b></p>
