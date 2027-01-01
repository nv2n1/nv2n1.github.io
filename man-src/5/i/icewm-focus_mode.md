---
title: "icewm-focus_mode(5)"
name: "icewm-focus_mode"
section: "5"
letter: "i"
url: "/docs/linux/man/5-icewm-focus_mode/"
description: "icewm-focus_mode – Defines the initial value for \"FocusMode\"."
---

<h3>NAME</h3>
<pre> icewm-focus_mode - icewm focus mode configuration file
</pre> <h3>SYNOPSIS</h3>
<pre> $ICEWM_PRIVCFG/focus_mode
 $XDG_CONFIG_HOME/icewm/focus_mode
 $HOME/.icewm/focus_mode
 /etc/X11/icewm/focus_mode
 /usr/share/icewm/focus_mode
</pre> <h3>DESCRIPTION</h3>
<p>Defines the initial value for &quot;FocusMode&quot;. Its default value is &quot;FocusMode=1&quot; (Click-to-focus). This can be changed via the menu. <b>icewm</b> will save the Focus menu choice in this file.</p> <h3>FORMAT</h3>
<p>The file contains a single line containing the preferences assignment for <b>FocusMode</b>.</p> <h3>EXAMPLES</h3>
<p>The following is my <i>focus_mode</i> file:</p>

<pre> FocusMode=2
</pre> <h3>FILES</h3>
<p>Locations for the <i>focus_mode</i> file are as follows:</p>

<pre> $ICEWM_PRIVCFG/focus_mode
 $XDG_CONFIG_HOME/icewm/focus_mode
 $HOME/.icewm/focus_mode
 /usr/share/icewm/focus_mode
 /usr/local/share/icewm/focus_mode
</pre>
<p>The locations are searched in the order listed; the first file found is read and the remainder ignored.</p> <h3>SEE ALSO</h3>
<p><b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1), <b>icewm-preferences</b>(5).</p> <h3>AUTHOR</h3>
<p>Brian Bidulock &lt;mailto:bidulock@openss7.org&gt;.</p> <h3>LICENSE</h3>
<p><b>IceWM</b> is licensed under the GNU Library General Public License. See the <i>COPYING</i> file in the distribution.</p>
