---
title: "icewm-shutdown(5)"
name: "icewm-shutdown"
section: "5"
letter: "i"
url: "/docs/linux/man/5-icewm-shutdown/"
description: "icewm-shutdown – Contains commands to be executed on icewm shutdown."
---

<h3>NAME</h3>
<pre> icewm-shutdown - icewm shutdown configuration file
</pre> <h3>SYNOPSIS</h3>
<pre> $ICEWM_PRIVCFG/shutdown
 $XDG_CONFIG_HOME/icewm/shutdown
 $HOME/.icewm/shutdown
 /etc/X11/icewm/shutdown
 /usr/share/icewm/shutdown
</pre> <h3>DESCRIPTION</h3>
<p>Contains commands to be executed on <b>icewm</b> shutdown. This is an executable script with commands to be executed in the last stage of <b>icewm</b> termination. Typically they may undo some of the effects of the <i>startup</i> script. It is run by <b><a href="/docs/linux/man/1-icewm-session/">icewm-session</a></b>(1) when <b>icewm</b> terminates.</p> <h3>FILES</h3>
<p>Locations for the <i>shutdown</i> file are as follows:</p>

<pre> $ICEWM_PRIVCFG/shutdown
 $XDG_CONFIG_HOME/icewm/shutdown
 $HOME/.icewm/shutdown
 /etc/X11/icewm/shutdown
 /usr/share/icewm/shutdown
</pre>
<p>The locations are searched in the order listed; the first file found is read and the remainder ignored.</p> <h3>SEE ALSO</h3>
<p><b><a href="/docs/linux/man/1-icewm-session/">icewm-session</a></b>(1), <b>icewm-startup</b>(5).</p> <h3>AUTHOR</h3>
<p>Brian Bidulock &lt;mailto:bidulock@openss7.org&gt;.</p> <h3>LICENSE</h3>
<p><b>IceWM</b> is licensed under the GNU Library General Public License. See the <i>COPYING</i> file in the distribution.</p>
