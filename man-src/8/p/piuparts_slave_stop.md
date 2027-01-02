---
title: "piuparts_slave_stop(8)"
name: "piuparts_slave_stop"
section: "8"
letter: "p"
url: "/docs/linux/man/8-piuparts_slave_stop/"
description: "piuparts_slave_stop – stop all running piuparts-slaves on a host"
---

<p>piuparts_slave_stop – stop all running piuparts-slaves on a host</p>
 <h2>SYNOPSIS</h2>
<pre><code>piuparts_slave_stop</code></pre><h2>DESCRIPTION</h2>
<p><i>piuparts_slave_stop</i> gracefully stops all running piuparts-slaves sessions on a host. Gracefully means that it asks the slaves to stop running and will patiently wait until all the piuparts-slaves have done so.</p>
<p>If more immediate action is required, use <i>piuparts_slave_join</i> and manual force instead.</p> <h2>OPTIONS</h2>
<p>There are no options to this command.</p> <h2>ENVIRONMENT</h2>
<p>Running piuparts in master-slave mode requires configuration in <i>/etc/piuparts</i>.</p> <h2>NOTES</h2>
<p>Make sure to also read <i>/usr/share/doc/piuparts-master/README_server.txt</i>.</p> <h2>SEE ALSO</h2>
<p><i>piuparts</i> (1), <i>piuparts_slave_join</i> (8)</p> <h2>AUTHOR</h2>
<p>Holger Levsen (&lt;holger@layer-acht.org&gt;)</p>
