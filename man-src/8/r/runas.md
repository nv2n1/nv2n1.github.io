---
title: "runas(8)"
name: "runas"
section: "8"
letter: "r"
url: "/docs/linux/man/8-runas/"
description: "runas – program to run daemons as non priviledge users"
---

<p>runas – program to run daemons as non priviledge users</p> <h2>SYNOPSIS</h2>
<pre><code>runas [-c directorio] [uid] [gid] [umask] [program] [[options]]</code></pre><h2>DESCRIPTION</h2>
<p><b>runas</b> is a small program that allows administrators a generic way to run daemons as non privileged users.</p>

<p><b>runas</b> is equivalent to using <b>su</b> but it strips off the environment and does not require the target user's shell to be legitimate (that is, listed under <b>/etc/shells</b>)</p>
<p>The main reason of using <b>runas</b> is to avoid having daemons run as the root user, in some cases this might be necessary (like login programs, such as <b>ssh</b> or <b>telnetd</b> that need to switch to the user making the connection) but in many cases it might not be necessary at all. It can be also a good replacement for <b>su</b>, since it prevents attacks to daemons through the use of environment variables. Just change (in your initialisation scripts under <b>/etc/init.d</b>) the line:</p>

 <p>su - daemon -c /usr/bin/blah</p>
 <p>to:</p>
 <p>runas daemon daemongroup /usr/bin/blah</p>
 <h2>OPTIONS</h2>
<p>This program just takes two command line options:</p>
<dl> 
<dt><b>-?</b> </dt> 
<dd>Show summary of options.</dd> 
<dt><b>-c</b><i>directory</i> </dt> 
<dd>Chroot the daemon to a specific directory before execution.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-chroot/">chroot</a>(2), <a href="/docs/linux/man/8-chroot/">chroot</a>(8)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Javier Fernandez-Sanguino Pen~a &lt;jfs@debian.org&gt; for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
