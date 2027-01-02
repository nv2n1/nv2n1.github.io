---
title: "mk-runscript(8)"
name: "mk-runscript"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mk-runscript/"
description: "mk-runscript – generate service scripts for runit"
---

<p>mk-runscript – generate service scripts for runit</p> <h2>SYNOPSIS</h2>
<pre><code>mk-runscript --add|--remove unprivilleged USER</code></pre><h2>DESCRIPTION</h2>
<p>Add or remove runscript into directory, specified by SVDIR environment variable. For a list of supported runscripts see below. These runscripts are too site-specific, so it is impossible to put them into binary package.</p>
<p>If SVDIR is not set and current user is not root, then <i>~/.service</i> directory is used. If current user is root, SVDIR defaults to <i>/etc/service.</i></p>
 <h3>unprivileged</h3>
<p>Makes sense only when invoked by root. Create a service named <i>unprivileged.USER</i> ; the service controls a <b>runsvdir</b> instance that belongs to the specified <i>USER</i> and supervises sevices linked in <i>USER's</i> <i>~/.service</i> directory.</p> <h2>SEE ALSO</h2>
<p><b>runsvdir</b>(8)</p> <h2>AUTHOR</h2>
<p>Dmitry Bogatov &lt;KAction@gnu.org&gt;</p>
