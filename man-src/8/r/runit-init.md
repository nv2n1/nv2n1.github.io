---
title: "runit-init(8)"
name: "runit-init"
section: "8"
letter: "r"
url: "/docs/linux/man/8-runit-init/"
description: "init – a UNIX process no 1"
---

<p>init – a UNIX process no 1</p> <h2>SYNOPSIS</h2>
<pre><code>init [ 0 | 6 ]</code></pre><h2>DESCRIPTION</h2>
<p><b>runit-init</b> is the first process the kernel starts. If <b>runit-init</b> is started as process no 1, it runs and replaces itself with <b>runit</b>(8).</p>
<p>If <b>runit-init</b> is started while the system is up, it must be either called as <b>init 0</b> or <b>init 6:</b></p>
<dl> 
<dt><b>init 0</b></dt> 
<dd>tells the Unix process no 1 to shutdown and halt the system. To signal <b>runit</b>(8) the system halt request, <b>runit-init</b> removes all permissions of the file <i>/etc/runit/reboot</i> (chmod 0), and sets the execute by owner permission of the file <i>/etc/runit/stopit</i> (chmod 100). Then a CONT signal is sent to <b>runit</b>(8).</dd> 
<dt><b>init 6</b></dt> 
<dd>tells the Unix process no 1 to shutdown and reboot the system. To signal <b>runit</b>(8) the system reboot request, <b>runit-init</b> sets the execute by owner permission of the files <i>/etc/runit/reboot</i> and <i>/etc/runit/stopit</i> (chmod 100). Then a CONT signal is sent to <b>runit</b>(8).</dd>
</dl> <h2>EXIT CODES</h2>
<p><b>runit-init</b> returns 111 on error, 0 in all other cases.</p> <h2>SEE ALSO</h2>
<p>runit(8), runsvdir(8), runsvchdir(8), sv(8), runsv(8), chpst(8), utmpset(8), svlogd(8)</p>
<p>https://smarden.org/runit/</p> <h2>AUTHOR</h2>
<p>Gerrit Pape &lt;pape@smarden.org&gt;</p>
