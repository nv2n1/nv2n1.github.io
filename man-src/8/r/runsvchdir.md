---
title: "runsvchdir(8)"
name: "runsvchdir"
section: "8"
letter: "r"
url: "/docs/linux/man/8-runsvchdir/"
description: "runsvchdir – change services directory of runsvdir(8)"
---

<p>runsvchdir – change services directory of runsvdir(8)</p> <h2>SYNOPSIS</h2>
<pre><code>runsvchdir dir</code></pre><h2>DESCRIPTION</h2>
<p><i>dir</i> is a services directory for the use with <b>runsvdir</b>(8). If <i>dir</i> does not start with a slash, it is searched in <b>runsvchdir</b>'s working directory, by default <i>/etc/runit/runsvdir/</i>. <i>dir</i> must not start with a dot.</p>
<p><b>runsvchdir</b> switches to its working directory, copies <i>current</i> to <i>previous</i>, and replaces <i>current</i> with a symlink pointing to <i>dir</i>.</p>
<p>Normally <i>/etc/service</i> is a symlink to <i>current</i>, and <b>runsvdir</b>(8) is running <i>/etc/service/</i>.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>RUNSVDIR</b></dt> 
<dd>The environment variable $RUNSVDIR overrides the default working directory <i>/etc/runit/runsvdir/</i>.</dd>
</dl> <h2>EXIT CODES</h2>
<p><b>runsvchdir</b> prints an error message and exits 111 on error. <b>runsvchdir</b> exits 0 on success.</p> <h2>FILES</h2><p> /etc/runit/runsvdir/previous <br/> /etc/runit/runsvdir/current <br/> /etc/runit/runsvdir/current.new</p> <h2>SEE ALSO</h2>
<p>runsvdir(8), runit(8), runit-init(8), sv(8), runsv(8)</p>
<p>https://smarden.org/runit/</p> <h2>AUTHOR</h2>
<p>Gerrit Pape &lt;pape@smarden.org&gt;</p>
