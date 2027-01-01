---
title: "Proc::ProcessTable::Process(3)"
name: "proc-processtable-process"
section: "3"
letter: "p"
url: "/docs/linux/man/3-proc-processtable-process/"
description: "Proc::ProcessTable::Process – Perl process objects"
---

<p>Proc::ProcessTable::Process – Perl process objects</p> <h2>SYNOPSIS</h2>
<pre><code> $process-&gt;kill(9);
 $process-&gt;priority(19);
 $process-&gt;pgrp(500);
 $uid = $process-&gt;uid;
 ...</code></pre><h2>DESCRIPTION</h2>
<p>This is a stub module to provide OO process attribute access for Proc::ProcessTable. Proc::ProcessTable::Process objects are constructed directly by Proc::ProcessTable; there is no constructor method, only accessors.</p> <h2>METHODS</h2>
<dl> 
<dt>kill</dt> 
<dd>Sends a signal to the process; just an aesthetic wrapper for perl's kill. Takes the signal (name or number) as an argument. Returns number of processes signalled.</dd> 
<dt>priority</dt> 
<dd>Get/set accessor; if called with a numeric argument, attempts to reset the process's priority to that number using perl's &lt;B&gt;setpriority function. Returns the process priority.</dd> 
<dt>pgrp</dt> 
<dd>Same as above for the process group.</dd> 
<dt>all other methods...</dt> 
<dd>are simple accessors that retrieve the process attributes for which they are named. Currently supported are:  <pre>  uid         UID of process
  gid         GID of process
  euid        effective UID of process           (Solaris only)
  egid        effective GID of process           (Solaris only)
  pid         process ID
  ppid        parent process ID
  spid        sprod ID                           (IRIX only)
  pgrp        process group
  sess        session ID
  cpuid       CPU ID of processor running on     (IRIX only)
  priority    priority of process
  ttynum      tty number of process
  flags       flags of process
  minflt      minor page faults                  (Linux only)
  cminflt     child minor page faults            (Linux only)
  majflt      major page faults                  (Linux only)
  cmajflt     child major page faults            (Linux only)
  utime       user mode time (1/100s of seconds) (Linux only)
  stime       kernel mode time                   (Linux only)
  cutime      child utime                        (Linux only)
  cstime      child stime                        (Linux only)
  time        user + system time                 
  ctime       child user + system time
  timensec    user + system nanoseconds part     (Solaris only)
  ctimensec   child user + system nanoseconds    (Solaris only)
  qtime       cumulative cpu time                (IRIX only)
  size        virtual memory size (bytes)
  rss         resident set size (bytes)
  wchan       address of current system call 
  fname       file name
  start       start time (seconds since the epoch)
  pctcpu      percent cpu used since process started
  state       state of process
  pctmem      percent memory                     
  cmndline    full command line of process
  ttydev      path of process's tty
  clname      scheduling class name              (IRIX only)
    </pre> <p>See the &quot;README.osname&quot; files in the distribution for more up-to-date information.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>J. Bargsten, D. Urist</p> <h2>SEE ALSO</h2>
<p>Proc::ProcessTable, <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
