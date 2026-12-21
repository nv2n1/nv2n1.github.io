---
title: "vigr(8)"
name: "vigr"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vigr/"
description: "vipw, vigr – edit the password, group, shadow-password or shadow-group file"
---

<p>vipw, vigr – edit the password, group, shadow-password or shadow-group file</p> <h2>SYNOPSIS</h2>
<p>vipw [options]</p><p>vigr [options]</p><h2>DESCRIPTION</h2>
<p>The <b>vipw</b> and <b>vigr</b> commands edit the files /etc/passwd and /etc/group, respectively. With the <b>-s</b> flag, they will edit the shadow versions of those files, /etc/shadow and /etc/gshadow, respectively. The programs will set the appropriate locks to prevent file corruption. When looking for an editor, the programs will first try the environment variable <b>$VISUAL</b>, then the environment variable <b>$EDITOR</b>, and finally the default editor, <b><a href="/docs/linux/man/1-vi/">vi</a></b>(1).</p> <h2>OPTIONS</h2>
<p>The options which apply to the <b>vipw</b> and <b>vigr</b> commands are:</p>
<p><b>-g</b>, <b>--group</b></p>
<p>Edit group database.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help message and exit.</p>
<p><b>-p</b>, <b>--passwd</b></p>
<p>Edit passwd database.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Quiet mode.</p>
<p><b>-R</b>, <b>--root</b> <i>CHROOT_DIR</i></p>
<p>Apply changes in the <i>CHROOT_DIR</i> directory and use the configuration files from the <i>CHROOT_DIR</i> directory. Only absolute paths are supported. No SELINUX support.</p>
<p><b>-s</b>, <b>--shadow</b></p>
<p>Edit shadow or gshadow database.</p> <h2>ENVIRONMENT</h2>
<p><b>VISUAL</b></p>
<p>Editor to be used.</p>
<p><b>EDITOR</b></p>
<p>Editor to be used if <b>VISUAL</b> is not set.</p> <h2>FILES</h2>
<p>/etc/group</p>
<p>Group account information.</p>
<p>/etc/gshadow</p>
<p>Secure group account information.</p>
<p>/etc/passwd</p>
<p>User account information.</p>
<p>/etc/shadow</p>
<p>Secure user account information.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-vi/">vi</a></b>(1), <b><a href="/docs/linux/man/5-group/">group</a></b>(5), <b><a href="/docs/linux/man/5-gshadow/">gshadow</a></b>(5) , <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5), , <b><a href="/docs/linux/man/5-shadow/">shadow</a></b>(5).</p>
