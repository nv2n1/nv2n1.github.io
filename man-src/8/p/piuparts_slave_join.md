---
title: "piuparts_slave_join(8)"
name: "piuparts_slave_join"
section: "8"
letter: "p"
url: "/docs/linux/man/8-piuparts_slave_join/"
description: "piuparts_slave_join – joins a running piuparts-slave session in screen"
---

<p>piuparts_slave_join – joins a running piuparts-slave session in screen</p>
 <h2>SYNOPSIS</h2>
<pre><code>piuparts_slave_join</code></pre><h2>DESCRIPTION</h2>
<p><i>piuparts_slave_join</i> joins a running piuparts-slave session in screen.</p> <h2>OPTIONS</h2>
<p>There are no options to this command.</p> <h2>ENVIRONMENT</h2>
<p>Running piuparts in master-slave mode requires configuration in <i>/etc/piuparts</i>.</p> <h2>NOTES</h2>
<p>Make sure to also read <i>/usr/share/doc/piuparts-master/README_server.txt</i>.</p>
<p>See <i>screen</i> (1) for full instructions on how to navigate between displays. In short:</p> 
<pre>*Ctrl-A &lt;n&gt;*::
   Navigates to display &lt;n&gt;. Slaves are found at screens 1 through 'slave-count', defined in the piuparts configuration file.
*Ctrl-A d*::
   Detach from *screen*. The session can be re-established with *piuparts-slave-join*.
</pre>
<h2>SEE ALSO</h2>
<p><i>piuparts</i> (1), <i>piuparts_slave_run</i> (8), <i>screen</i> (1)</p> <h2>AUTHOR</h2>
<p>Holger Levsen (&lt;holger@layer-acht.org&gt;)</p>
