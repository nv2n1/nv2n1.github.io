---
title: "icewm-startup(5)"
name: "icewm-startup"
section: "5"
letter: "i"
url: "/docs/linux/man/5-icewm-startup/"
description: "icewm-startup – The startup file contains commands to be executed on icewm startup."
---

<h3>NAME</h3>
<pre> icewm-startup - icewm startup configuration file
</pre> <h3>SYNOPSIS</h3>
<pre> $ICEWM_PRIVCFG/startup
 $XDG_CONFIG_HOME/icewm/startup
 $HOME/.icewm/startup
 /etc/X11/icewm/startup
 /usr/share/icewm/startup
</pre> <h3>DESCRIPTION</h3>
<p>The <i>startup</i> file contains commands to be executed on <b>icewm</b> startup. This is an executable script. Typically the commands tweak X11 settings and launch some applications that always need to be active. It is run by <b><a href="/docs/linux/man/1-icewm-session/">icewm-session</a></b>(1) when <b>icewm</b> starts.</p> <h3>EXAMPLES</h3>
<pre> #!/bin/bash
 xset r rate 250 32
 flameshot &amp;
 volumeicon &amp;
 redshift-gtk &amp;
 picom -b
</pre>
<p>Remember to &quot;chmod +x ~/.icewm/startup&quot;. The first line must be a hash-bang, followed by the path of your script interpreter or shell.</p> <h3>FILES</h3>
<p>Locations for the <i>startup</i> file are as follows:</p>

<pre> $ICEWM_PRIVCFG/startup
 $XDG_CONFIG_HOME/icewm/startup
 $HOME/.icewm/startup
 /etc/X11/icewm/startup
 /usr/share/icewm/startup
</pre>
<p>The locations are searched in the order listed; the first file found is executed and the remainder ignored.</p> <h3>SEE ALSO</h3>
<p><b><a href="/docs/linux/man/1-icewm-session/">icewm-session</a></b>(1), <b>icewm-shutdown</b>(5).</p> <h3>AUTHOR</h3>
<p>Brian Bidulock &lt;mailto:bidulock@openss7.org&gt;.</p> <h3>LICENSE</h3>
<p><b>IceWM</b> is licensed under the GNU Library General Public License. See the <i>COPYING</i> file in the distribution.</p>
