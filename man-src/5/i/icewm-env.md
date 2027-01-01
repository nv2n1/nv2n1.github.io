---
title: "icewm-env(5)"
name: "icewm-env"
section: "5"
letter: "i"
url: "/docs/linux/man/5-icewm-env/"
description: "icewm-env – icewm-session(1) loads additional environment variables from the file env before it does anything else."
---

<h3>NAME</h3>
<pre> icewm-env - icewm environment configuration file
</pre> <h3>SYNOPSIS</h3>
<pre> $ICEWM_PRIVCFG/env
 $XDG_CONFIG_HOME/icewm/env
 $HOME/.icewm/env
 /etc/X11/icewm/env
 /usr/share/icewm/env
</pre> <h3>DESCRIPTION</h3>
<p><b><a href="/docs/linux/man/1-icewm-session/">icewm-session</a></b>(1) loads additional environment variables from the file <i>env</i> before it does anything else. These variables are then propagated to all other processes, including <b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1), via their environment.</p> <h3>FORMAT</h3>
<p>Each line is subjected to POSIX shell expansion by <b><a href="/docs/linux/man/3-wordexp/">wordexp</a></b>(3). Comment lines starting by a hash-sign (&quot;#&quot;) are ignored. <b><a href="/docs/linux/man/1-icewm-session/">icewm-session</a></b>(1) will load those expanded lines that contain a name, followed by an equals sign, followed by the value (which may be empty).</p>
<p>The word <b>unset</b> begins a line with names to be removed from the environment.</p> <h3>EXAMPLES</h3>
<pre> # This is a comment.
 # And another.
 XDG_CURRENT_DESKTOP=&quot;ICEWM&quot;
 XDG_MENU_PREFIX=&quot;unexicon-&quot;
 START_DATE=`date`
 START_FROM=`pwd`
</pre> <h3>FILES</h3>
<p><b><a href="/docs/linux/man/1-icewm-session/">icewm-session</a></b>(1) looks for the <i>env</i> file in the following locations:</p>

<pre> $ICEWM_PRIVCFG/env
 $XDG_CONFIG_HOME/icewm/env
 $HOME/.icewm/env
 /etc/X11/icewm/env
 /usr/share/icewm/env
</pre>
<p>The locations are searched in the order listed; the first file found is read and the remainder ignored.</p> <h3>SEE ALSO</h3>
<p><b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1), <b><a href="/docs/linux/man/1-icewm-session/">icewm-session</a></b>(1), <b>icewm-startup</b>(5).</p> <h3>AUTHOR</h3>
<p>Brian Bidulock &lt;mailto:bidulock@openss7.org&gt;.</p> <h3>LICENSE</h3>
<p><b>IceWM</b> is licensed under the GNU Library General Public License. See the <i>COPYING</i> file in the distribution.</p>
