---
title: "piuparts_slave_run(8)"
name: "piuparts_slave_run"
section: "8"
letter: "p"
url: "/docs/linux/man/8-piuparts_slave_run/"
description: "piuparts_slave_run – start up piuparts-slave instance(s) in screen"
---

<p>piuparts_slave_run – start up piuparts-slave instance(s) in screen</p>
 <h2>SYNOPSIS</h2>
<pre><code>piuparts_slave_run ['SLAVE-NUMBERS']</code></pre><h2>DESCRIPTION</h2>
<p><i>piuparts_slave_run</i> runs piuparts-slave instance(s) in <i>screen</i> which run <i>piuparts</i> tests which test whether Debian packages handle installation, upgrading, and removal correctly.</p>
<p>By default, <i>piuparts_slave_run</i> will start the number of slaves specified by the 'slave-count' parameter in the piuparts.conf file. If 'slave-count' is not defined, a single slave will be started. If a single argument is supplied to <i>piuparts_slave_run</i>, consisting of a space-separated list of numbers between 1 and 'slave-count', only those slaves will be started.</p> <h2>OPTIONS</h2>
<p>There are no options to this command currently. Note however that <i>this interface is under development</i> and may change.</p> <h2>ENVIRONMENT</h2>
<p>Running piuparts in master-slave mode requires configuration in <i>/etc/piuparts</i>.</p> <h2>BUGS</h2>
<p><i>piuparts_slave_run</i> should be able to run slaves in different ways: 1. all, in a new screen (only this is implemented at the moment) 2. a specific one, in a specified screen slot in a (running) screen 3. append one to a (running) screen using a &quot;random&quot; slot 4. start slave in the current directory in the current shell in foreground.</p> <h2>NOTES</h2>
<p>Make sure to also read <i>/usr/share/doc/piuparts-master/README_server.txt</i>.</p> <h2>SEE ALSO</h2>
<p><i>piuparts</i> (1), <i>piuparts_slave_join</i> (8), <i>piuparts_slave_stop</i> (8), <i>screen</i> (1)</p> <h2>AUTHOR</h2>
<p>Holger Levsen (&lt;holger@layer-acht.org&gt;)</p>
