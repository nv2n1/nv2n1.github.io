---
title: "clientlaunch.cfg(5)"
name: "clientlaunch-cfg"
section: "5"
letter: "c"
url: "/docs/linux/man/5-clientlaunch-cfg/"
description: "clientlaunch.cfg – Task definitions for the xymonlaunch utility"
---

<p>clientlaunch.cfg – Task definitions for the xymonlaunch utility</p>
 <h2>SYNOPSIS</h2>
<pre><code>~xymon/client/etc/clientlaunch.cfg</code></pre><h2>DESCRIPTION</h2>
<p>The clientlaunch.cfg file holds the list of tasks that xymonlaunch runs on a Xymon client. This is typically just the Xymon client itself, but you can add custom test scripts here and have them executed regularly by the Xymon scheduler.</p>
 <h2>FILE FORMAT</h2>
<p>See the <i>tasks.cfg(5)</i> description.</p>
 <h2>SEE ALSO</h2>
<p>xymonlaunch(8), xymon(7)</p>
