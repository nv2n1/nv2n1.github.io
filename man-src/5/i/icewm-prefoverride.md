---
title: "icewm-prefoverride(5)"
name: "icewm-prefoverride"
section: "5"
letter: "i"
url: "/docs/linux/man/5-icewm-prefoverride/"
description: "icewm-prefoverride – Settings that override the settings from a theme."
---

<h3>NAME</h3>
<pre> icewm-prefoverride - override themable preferences file
</pre> <h3>SYNOPSIS</h3>
<pre> $ICEWM_PRIVCFG/prefoverride
 $XDG_CONFIG_HOME/icewm/prefoverride
 $HOME/.icewm/prefoverride
 /etc/X11/icewm/prefoverride
 /usr/share/icewm/prefoverride
</pre> <h3>DESCRIPTION</h3>
<p>Settings that override the settings from a theme. Some of the <b>icewm</b> preferences that control the look may be set by the theme. However, the settings in this <i>prefoverride</i> file override that. It is safe to leave this file empty initially. Note that this file is meant for themable preferences and a few icewm startup settings cannot be set here, like &quot;Splash&quot;.</p> <h3>FILES</h3>
<p>Locations for the <i>prefoverride</i> file are as follows:</p>

<pre> $ICEWM_PRIVCFG/prefoverride
 $XDG_CONFIG_HOME/icewm/prefoverride
 $HOME/.icewm/prefoverride
 /etc/X11/icewm/prefoverride
 /usr/share/icewm/prefoverride
</pre>
<p>The locations are searched in the order listed; the first file found is read and the remainder ignored.</p> <h3>SEE ALSO</h3>
<p><b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1), <b>icewm-preferences</b>(5).</p> <h3>AUTHOR</h3>
<p>Brian Bidulock &lt;mailto:bidulock@openss7.org&gt;.</p> <h3>LICENSE</h3>
<p><b>IceWM</b> is licensed under the GNU Library General Public License. See the <i>COPYING</i> file in the distribution.</p>
