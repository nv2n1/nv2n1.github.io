---
title: "softlimit(8)"
name: "softlimit"
section: "8"
letter: "s"
url: "/docs/linux/man/8-softlimit/"
description: "softlimit – runs another program with new resource limits."
---

<p>softlimit – runs another program with new resource limits.</p> <h2>SYNOPSIS</h2>
<pre><code>softlimit [ opts ] child</code></pre><h2>DESCRIPTION</h2>
<p><i>opts</i> is a series of getopt-style options. <i>child</i> consists of one or more arguments.</p>
<p><b>softlimit</b> sets soft resource limits as specified by <i>opts</i>. It then runs <i>child</i>.</p> <h2>OPTIONS</h2>
<p>In each of the following <i>opts</i><b>,</b> <i>n</i> may be =, indicating that the soft limit should be set equal to the hard limit.</p>
<p><i>opts</i> <b>controlling memory use:</b></p>

<dl> 
<dt><b>-m <i>n</i></b></dt> 
<dd>Same as <b>-d</b> <i>n</i> <b>-s</b> <i>n</i> <b>-l</b> <i>n</i> <b>-a</b> <i>n</i>.</dd> 
<dt><b>-d <i>n</i></b></dt> 
<dd>Limit the data segment per process to <i>n</i> bytes.</dd> 
<dt><b>-s <i>n</i></b></dt> 
<dd>Limit the stack segment per process to <i>n</i> bytes.</dd> 
<dt><b>-l <i>n</i></b></dt> 
<dd>Limit the locked physical pages per process to <i>n</i> bytes. This option has no effect on some operating systems.</dd> 
<dt><b>-a <i>n</i></b></dt> 
<dd>Limit the total of all segments per process to <i>n</i> bytes. This option has no effect on some operating systems.</dd> 
<dt><b>-o <i>n</i></b></dt> 
<dd>Limit the number of open file descriptors per process to <i>n</i>. This option has no effect on some operating systems.</dd> 
<dt><b>-p <i>n</i></b></dt> 
<dd>Limit the number of processes per uid to <i>n</i>.</dd>
</dl>
<p><i>opts</i> <b>controlling file sizes:</b></p>
<dl> 
<dt><b>-f <i>n</i></b></dt> 
<dd>Limit output file sizes to <i>n</i> bytes.</dd> 
<dt><b>-c <i>n</i></b></dt> 
<dd>Limit core file sizes to <i>n</i> bytes.</dd>
</dl>
<p><b>Efficiency</b> <i>opts:</i></p>
<dl> 
<dt><b>-r <i>n</i></b></dt> 
<dd>Limit the resident set size to <i>n</i> bytes. This limit is not enforced unless physical memory is full.</dd> 
<dt><b>-t <i>n</i></b></dt> 
<dd>Limit the CPU time to <i>n</i> seconds. This limit is not enforced except that the process receives a SIGXCPU signal after <i>n</i> seconds.</dd>
</dl> <h2>SEE ALSO</h2>
<p>supervise(8), svc(8), svok(8), svstat(8), svscanboot(8), svscan(8), readproctitle(8), fghack(8), pgrphack(8), multilog(8), tai64n(8), tai64nlocal(8), setuidgid(8), envuidgid(8), envdir(8), setlock(8)</p>
<p>http://cr.yp.to/daemontools.html</p>
