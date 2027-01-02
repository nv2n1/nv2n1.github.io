---
title: "runit(8)"
name: "runit"
section: "8"
letter: "r"
url: "/docs/linux/man/8-runit/"
description: "runit – a UNIX process no 1"
---

<p>runit – a UNIX process no 1</p> <h2>SYNOPSIS</h2>
<pre><code>runit</code></pre><h2>DESCRIPTION</h2>
<p><b>runit</b> must be run as Unix process no 1. It performs the system's booting, running, and shutdown in three stages:</p> <h2>STAGE 1</h2>
<p><b>runit</b> runs <i>/etc/runit/1</i> and waits for it to terminate. The system's one time tasks are done here. <i>/etc/runit/1</i> has full control of <i>/dev/console</i> to be able to start an emergency shell if the one time initialization tasks fail. If <i>/etc/runit/1</i> crashes, or exits 100, <b>runit</b> will skip stage 2 and enter stage 3.</p> <h2>STAGE 2</h2>
<p><b>runit</b> runs <i>/etc/runit/2</i>, which should not return until system shutdown; if it crashes, or exits 111, it will be restarted. Normally <i>/etc/runit/2</i> starts <b>runsvdir</b>(8). <b>runit</b> is able to handle the ctrl-alt-del keyboard request in stage 2, see below.</p> <h2>STAGE 3</h2>
<p>If <b>runit</b> is told to shutdown the system, or stage 2 returns, it terminates stage 2 if it is running, and runs <i>/etc/runit/3</i>. The systems tasks to shutdown and possibly halt or reboot the system are done here. If stage 3 returns, <b>runit</b> checks if the file <i>/etc/runit/reboot</i> exists and has the execute by owner permission set. If so, the system is rebooted, it's halted otherwise. If <i>/etc/runit/nosync</i> exists, <b>runit</b> doesn't invoke sync(). This is useful in vservers.</p> <h2>CTRL-ALT-DEL</h2>
<p>If <b>runit</b> receives the ctrl-alt-del keyboard request and the file <i>/etc/runit/ctrlaltdel</i> exists and has the execute by owner permission set, <b>runit</b> runs <i>/etc/runit/ctrlaltdel</i>, waits for it to terminate, and then sends itself a CONT signal.</p> <h2>SIGNALS</h2>
<p><b>runit</b> only accepts signals in stage 2.</p>
<p>If <b>runit</b> receives a CONT signal and the file <i>/etc/runit/stopit</i> exists and has the execute by owner permission set, <b>runit</b> is told to shutdown the system.</p>
<p>If <b>runit</b> receives an INT signal, a ctrl-alt-del keyboard request is triggered.</p>
<p>If <b>runit</b> receives a PWR signal and the file <i>/etc/runit/pwrfail</i> exists and has the execute by owner permission set, <b>runit</b> sets the execute by owner permission on <i>/etc/runit/stopit ;</i> then it runs <i>/etc/runit/pwrfail</i>, waits for it to terminate and sends itself a CONT signal. On platforms where PWR is not defined, USR2 is used instead.</p> <h2>ENVIRONMENT</h2>
<p>When the <i>runitdir=name</i> variable is set and <b>runit</b> is init, <b>runit</b> will check if a directory named <i>name</i> exists in <i>/etc/runit/runsvdir/</i> and then will use <b>runsvchdir</b> to change the directory of <b>runsvdir</b> to <i>name</i> in place of the default.</p>
<p>If <i>runitdir</i> is set to <i>runitdir=solo</i> <b>runit</b> will use the <i>solo</i> directory for <b>runsvdir</b> and it will also refrain from start any sysv service that is enabled in <i>/etc/rc2.d/</i> This is intended for use with containers that need to start only some selected services.</p> <h2>SEE ALSO</h2>
<p>runit-init(8), runsvdir(8), runsvchdir(8), sv(8), runsv(8), chpst(8), utmpset(8), svlogd(8)</p>
<p>https://smarden.org/runit/</p> <h2>AUTHOR</h2>
<p>Gerrit Pape &lt;pape@smarden.org&gt;</p>
