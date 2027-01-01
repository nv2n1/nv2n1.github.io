---
title: "btraceback(1)"
name: "btraceback"
section: "1"
letter: "b"
url: "/docs/linux/man/1-btraceback/"
description: "btraceback – wrapper script around gdb and bsmtp"
---

<p> btraceback – wrapper script around gdb and bsmtp</p>
 <h2>SYNOPSIS</h2>
<pre><code>btraceback /path/to/binary pid</code></pre><h2>DESCRIPTION</h2>
<p><b>btraceback</b> is a wrapper shell script around the <b>gdb</b> debugger (or <b>dbx</b> on Solaris systems) and <b>bsmtp</b>, provided for debugging purposes.</p>
 <h2>USAGE</h2>
<p><b>btraceback</b> is called by the exception handlers of the Bacula daemons during a crash. It can also be called interactively to view the current state of the threads belonging to a process, but this is not recommended unless you are trying to debug a problem (see below).</p>
 <h2>NOTES</h2>
<p>In order to work properly, debugging symbols must be available to the debugger on the system, and gdb, or dbx (on Solaris systems) must be available in the <b>$PATH</b>.</p>
<p>If the Director or Storage daemon runs under a non-root uid, you will probably need to be modify the <b>btraceback</b> script to elevate privileges for the call to <b>gdb</b>/<b>dbx</b>, to ensure it has the proper permissions to debug when called by the daemon.</p>
<p>Although Bacula's use of <b>btraceback</b> within its exception handlers is always safe, manual or interactive use of <b>btraceback</b> is subject to the same risks than live debugging of any program, which means it could cause Bacula to crash under rare and abnormal circumstances. Consequently we do not recommend manual use of <b>btraceback</b> in production environments unless it is required for debugging a problem.</p>
 <h2>ENVIRONMENT</h2>
<p><b>btracback</b> relies on <b>$PATH</b> to find the debugger.</p>
 <h2>FILES</h2>
<dl> 
<dt><i>/usr/libexec/bacula/btraceback</i></dt> 

</dl>
<p>The script itself.</p>
<dl> 
<dt><i>/usr/sbin/btraceback</i></dt> 

</dl>
<p>symbolic link to <i>/usr/libexec/bacula/btraceback</i></p>
<dl> 
<dt><i>/etc/bacula/scripts/btraceback.gdb</i></dt> 

</dl>
<p>the GDB command batch used to output a stack trace</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Lucas B. Cohen &lt;lbc@members.fsf.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-bsmtp/">bsmtp</a></b>(1) This man page document is released under the BSD 2-Clause license.</p>
