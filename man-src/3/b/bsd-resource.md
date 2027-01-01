---
title: "BSD::Resource(3)"
name: "bsd-resource"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bsd-resource/"
description: "BSD::Resource – BSD process resource limit and priority functions"
---

<p>BSD::Resource – BSD process resource limit and priority functions</p> <h2>SYNOPSIS</h2>
<pre><code>        use BSD::Resource;
        #
        # the process resource consumption so far
        #
        ($usertime, $systemtime,
         $maxrss, $ixrss, $idrss, $isrss, $minflt, $majflt, $nswap,
         $inblock, $oublock, $msgsnd, $msgrcv,
         $nsignals, $nvcsw, $nivcsw) = getrusage($ru_who);
        $rusage = getrusage($ru_who);
        #
        # the process resource limits
        #
        ($nowsoft, $nowhard) = getrlimit($resource);
        $rlimit = getrlimit($resource);
        $success = setrlimit($resource, $newsoft, $newhard);
        #
        # the process scheduling priority
        #
        $nowpriority = getpriority($pr_which, $pr_who);
        $success = setpriority($pr_which, $pr_who, $priority);
        # The following is not a BSD function.
        # It is a Perlish utility for the users of BSD::Resource.
        $rlimits = get_rlimits();</code></pre><h2>DESCRIPTION</h2> <h3>getrusage</h3>
<pre>        ($usertime, $systemtime,
         $maxrss, $ixrss, $idrss, $isrss, $minflt, $majflt, $nswap,
         $inblock, $oublock, $msgsnd, $msgrcv,
         $nsignals, $nvcsw, $nivcsw) = getrusage($ru_who);
        $rusage = getrusage($ru_who);
        # $ru_who argument is optional; it defaults to RUSAGE_SELF
        $rusage = getrusage();
</pre>
<p>The $ru_who argument is either &quot;RUSAGE_SELF&quot; (the current process) or &quot;RUSAGE_CHILDREN&quot; (all the child processes of the current process) or it maybe left away in which case &quot;RUSAGE_SELF&quot; is used.</p>
<p>The &quot;RUSAGE_CHILDREN&quot; is the total sum of all the so far <i>terminated</i> (either successfully or unsuccessfully) child processes: there is no way to find out information about child processes still running.</p>
<p>On some systems (those supporting both <b>getrusage()</b> with the POSIX threads) there can also be &quot;RUSAGE_THREAD&quot;. The BSD::Resource supports the &quot;RUSAGE_THREAD&quot; if it is present but understands nothing more about the POSIX threads themselves. Similarly for &quot;RUSAGE_BOTH&quot;: some systems support retrieving the sums of the self and child resource consumptions simultaneously.</p>
<p>In list context <b>getrusage()</b> returns the current resource usages as a list. On failure it returns an empty list.</p>
<p>The elements of the list are, in order: 	index	name		meaning usually (quite system dependent)</p>

<pre>         0      utime           user time
         1      stime           system time
         2      maxrss          maximum shared memory or current resident set
         3      ixrss           integral shared memory
         4      idrss           integral or current unshared data
         5      isrss           integral or current unshared stack
         6      minflt          page reclaims
         7      majflt          page faults
         8      nswap           swaps
         9      inblock         block input operations
        10      oublock         block output operations
        11      msgsnd          messages sent
        12      msgrcv          messaged received
        13      nsignals        signals received
        14      nvcsw           voluntary context switches
        15      nivcsw          involuntary context switches
</pre>
<p>In scalar context <b>getrusage()</b> returns the current resource usages as a an object. The object can be queried via methods named exactly like the middle column, <i>name</i>, in the above table.</p>

<pre>        $ru = getrusage();
        print $ru-&gt;stime, &quot;\n&quot;;
        $total_context_switches = $ru-&gt;nvcsw + $ru-&gt;nivcsw;
</pre>
<p>For a detailed description about the values returned by <b>getrusage()</b> please consult your usual C programming documentation about <b>getrusage()</b> and also the header file &quot;&lt;sys/resource.h&gt;&quot;. (In <b>Solaris</b>, this might be &quot;&lt;sys/rusage.h&gt;&quot;).</p>
<p>See also &quot;KNOWN ISSUES&quot;.</p> <h3>getrlimit</h3>
<pre>        ($nowsoft, $nowhard) = getrlimit($resource);
        $rlimit = getrlimit($resource);
</pre>
<p>The $resource argument can be one of</p>

<pre>        $resource               usual meaning           usual unit
        RLIMIT_CPU              CPU time                seconds
        RLIMIT_FSIZE            file size               bytes
        RLIMIT_DATA             data size               bytes
        RLIMIT_STACK            stack size              bytes
        RLIMIT_CORE             coredump size           bytes
        RLIMIT_RSS              resident set size       bytes
        RLIMIT_MEMLOCK          memory locked data size bytes
        RLIMIT_NPROC            number of processes     1
        RLIMIT_NOFILE           number of open files    1
        RLIMIT_OFILE            number of open files    1
        RLIMIT_OPEN_MAX         number of open files    1
        RLIMIT_LOCKS            number of file locks    1
        RLIMIT_AS               (virtual) address space bytes
        RLIMIT_VMEM             virtual memory (space)  bytes
        RLIMIT_PTHREAD          number of pthreads      1
        RLIMIT_TCACHE           maximum number of       1
                                cached threads
        RLIMIT_AIO_MEM          maximum memory locked   bytes
                                for POSIX AIO
        RLIMIT_AIO_OPS          maximum number          1
                                for POSIX AIO ops
        RLIMIT_FREEMEM          portion of the total memory
        RLIMIT_NTHR             maximum number of       1
                                threads
        RLIMIT_NPTS             maximum number of       1
                                pseudo-terminals
        RLIMIT_RSESTACK         RSE stack size          bytes
        RLIMIT_SBSIZE           socket buffer size      bytes
        RLIMIT_SWAP             maximum swap size       bytes
        RLIMIT_MSGQUEUE         POSIX mq size           bytes
        RLIMIT_RTPRIO           maximum RT priority     1
        RLIMIT_RTTIME           maximum RT time         microseconds
        RLIMIT_SIGPENDING       pending signals         1
</pre>
<p><b>What limits are available depends on the operating system</b>.</p>
<p>See below for get_rlimits() on how to find out which limits are available, for the exact documentation consult the documentation of your operating system (setrlimit documentation, usually).</p>
<p>The two groups (&quot;NOFILE&quot;, &quot;OFILE&quot;, &quot;OPEN_MAX&quot;) and (&quot;AS&quot;, &quot;VMEM&quot;) are aliases within themselves.</p>
<p>Two meta-resource-symbols might exist</p>

<pre>        RLIM_NLIMITS
        RLIM_INFINITY
</pre>
<p>&quot;RLIM_NLIMITS&quot; being the number of possible (but not necessarily fully supported) resource limits, see also the <b>get_rlimits()</b> call below. &quot;RLIM_INFINITY&quot; is useful in <b>setrlimit()</b>, the &quot;RLIM_INFINITY&quot; is often represented as minus one (-1).</p>
<p>In list context getrlimit() returns the current soft and hard resource limits as a list. On failure it returns an empty list.</p>
<p>Processes have soft and hard resource limits. On crossing the soft limit they receive a signal (for example the &quot;SIGXCPU&quot; or &quot;SIGXFSZ&quot;, corresponding to the &quot;RLIMIT_CPU&quot; and &quot;RLIMIT_FSIZE&quot;, respectively). The processes can trap and handle some of these signals, please see &quot;Signals&quot; in perlipc. After the hard limit the processes will be ruthlessly killed by the &quot;KILL&quot; signal which cannot be caught.</p>
<p><b>NOTE</b>: the level of 'support' for a resource varies. Not all the systems</p>

<pre>        a) even recognise all those limits
        b) really track the consumption of a resource
        c) care (send those signals) if a resource limit is exceeded
</pre>
<p>Again, please consult your usual C programming documentation.</p>
<p>One notable exception for the better: officially <b>HP-UX</b> does not support <b>getrlimit()</b> at all but for the time being, it does seem to.</p>
<p>In scalar context getrlimit() returns the current soft limit. On failure it returns &quot;undef&quot;.</p> <h3>getpriority</h3>
<pre>        # $pr_which can be PRIO_USER, PRIO_PROCESS, or PRIO_PGRP,
        # and in some systems PRIO_THREAD
        $nowpriority = getpriority($pr_which, $pr_who);
        # the default $pr_who is 0 (the current $pr_which)
        $nowpriority = getpriority($pr_which);
        # the default $pr_which is PRIO_PROCESS (the process priority)
        $nowpriority = getpriority();
</pre>
<p><b>getpriority()</b> returns the current priority. <b>NOTE</b>: <b>getpriority()</b> can return zero or negative values completely legally. On failure <b>getpriority()</b> returns &quot;undef&quot; (and $! is set as usual).</p>
<p>The priorities returned by <b>getpriority()</b> are in the (inclusive) range &quot;PRIO_MIN&quot;...&quot;PRIO_MAX&quot;. The $pr_which argument can be any of PRIO_PROCESS (a process) &quot;PRIO_USER&quot; (a user), or &quot;PRIO_PGRP&quot; (a process group). The $pr_who argument tells which process/user/process group, 0 signifying the current one.</p>
<p>Usual values for &quot;PRIO_MIN&quot;, &quot;PRIO_MAX&quot;, are -20, 20. A negative value means better priority (more impolite process), a positive value means worse priority (more polite process).</p> <h3>setrlimit</h3>
<pre>        $success = setrlimit($resource, $newsoft, $newhard);
</pre>
<p><b>setrlimit()</b> returns true on success and &quot;undef&quot; on failure.</p>
<p><b>NOTE</b>: A normal user process can only lower its resource limits. Soft or hard limit &quot;RLIM_INFINITY&quot; means as much as possible, the real hard limits are normally buried inside the kernel and are <b>very</b> system-dependent.</p>
<p><b>NOTE</b>: Even the soft limit that is actually set might be lower than what requested for various reasons. One possibility is that the actual limit on a resource might be controlled by some system variable (e.g. in BSD systems the RLIMIT_NPROC can be capped by the system variable &quot;maxprocperuid&quot;, try &quot;sysctl -a kern.maxprocperuid&quot;), or in many environments core dumping has been disabled from normal user processes. Another possibility is that a limit is rounded down to some alignment or granularity, for example the memory limits might be rounded down to the closest 4 kilobyte boundary. In other words, do not expect to be able to <b>setrlimit()</b> a limit to a value and then be able to read back the same value with <b>getrlimit()</b>.</p> <h3>setpriority</h3>
<pre>        $success = setpriority($pr_which, $pr_who, $priority);
        # NOTE! If there are two arguments the second one is
        # the new $priority (not $pr_who) and the $pr_who is
        # defaulted to 0 (the current $pr_which)
        $success = setpriority($pr_which, $priority);
        # The $pr_who defaults to 0 (the current $pr_which) and
        # the $priority defaults to half of the PRIO_MAX, usually
        # that amounts to 10 (being a nice $pr_which).
        $success = setpriority($pr_which);
        # The $pr_which defaults to PRIO_PROCESS.
        $success = setpriority();
</pre>
<p><b>setpriority()</b> is used to change the scheduling priority. A positive priority means a more polite process/process group/user; a negative priority means a more impolite process/process group/user. The priorities handled by <b>setpriority()</b> are [&quot;PRIO_MIN&quot;,&quot;PRIO_MAX&quot;]. A normal user process can only lower its priority (make it more positive).</p>
<p><b>NOTE</b>: A successful call returns 1, a failed one 0.</p>
<p>See also &quot;KNOWN ISSUES&quot;.</p> <h3>times</h3>
<pre>        use BSD::Resource qw(times);
        ($user, $system, $child_user, $child_system) = times();
</pre>
<p>The BSD::Resource module offers a <b>times()</b> implementation that has usually slightly better time granularity than the <b>times()</b> by Perl core. The time granularity of the latter is usually 1/60 seconds while the former may achieve submilliseconds.</p>
<p><b>NOTE</b>: The current implementation uses two <b>getrusage()</b> system calls: one with RUSAGE_SELF and one with RUSAGE_CHILDREN. Therefore the operation is not `atomic': the times for the children are recorded a little bit later.</p>
<p><b>NOTE</b>: <b>times()</b> is not imported by default by BSD::Resource. You need to tell that you want to use it.</p>
<p><b>NOTE: times() is not a &quot;real BSD&quot; function. It is older UNIX.</b></p> <h3>get_rlimits</h3>
<pre>        use BSD::Resource qw{get_rlimits};
        my $limits = get_rlimits();
</pre>
<p><b>NOTE: This is not a real BSD function. It is a convenience function</b> <b>introduced by BSD::Resource.</b></p>
<p><b>get_rlimits()</b> returns a reference to hash which has the names of the available resource limits as keys and their indices (those which are needed as the first argument to <b>getrlimit()</b> and <b>setrlimit()</b>) as values. For example:</p>

<pre>        use BSD::Resource qw{get_rlimits};
        my $limits = get_rlimits();
        for my $name (keys %$limits) {
          my ($soft, $hard) = BSD::Resource::getrlimit($limits-&gt;{$name});
          print &quot;$name soft $soft hard $hard\n&quot;;
        }
</pre>
<p>Note that a limit of -1 means unlimited.</p> <h2>ERRORS</h2>
<dl> 
<dt>•</dt> 
<dd>   <pre>        Your vendor has not defined BSD::Resource macro ...
    </pre> <p>The code tried to call getrlimit/setrlimit for a resource limit that your operating system vendor/supplier does not support. Portable code should use <b>get_rlimits()</b> to check which resource limits are defined.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<pre>        # the user and system times so far by the process itself
        ($usertime, $systemtime) = getrusage();
        # ditto in OO way
        $ru = getrusage();
        $usertime   = $ru-&gt;utime;
        $systemtime = $ru-&gt;stime;
        # get the current priority level of this process
        $currprio = getpriority();
</pre> <h2>KNOWN ISSUES</h2>
<p>In <b>AIX</b> (at least version 3, maybe later also releases) if the BSD compatibility library is not installed or not found by the BSD::Resource installation procedure and when using the <b>getpriority()</b> or <b>setpriority()</b>, the &quot;PRIO_MIN&quot; is 0 (corresponding to -20) and &quot;PRIO_MAX&quot; is 39 (corresponding to 19, the BSD priority 20 is unreachable).</p>
<p>In <b>HP-UX</b> the <b>getrusage()</b> is not Officially Supported at all but for the time being, it does seem to be.</p>
<p>In <b>Mac OS X</b> a normal user cannot raise the &quot;RLIM_NPROC&quot; over the maxprocperuid limit (the default value is 266, try the command &quot;sysctl -a kern.maxprocperuid&quot;).</p>
<p>In <b>NetBSD</b> &quot;RLIMIT_STACK&quot; <b>setrlimit()</b> calls fail.</p>
<p>In <b>Cygwin</b> &quot;RLIMIT_STACK&quot; setrlimit calls fail. Also, <b>setrlimit()</b> &quot;RLIMIT_NOFILE/RLIMIT_OFILE/RLIMIT_OFILE&quot; calls return success, but then the subsequent getrlimit calls show that the limits didn't really change.</p>
<p>Because not all UNIX kernels are BSD and also because of the sloppy support of <b>getrusage()</b> by many vendors many of the <b>getrusage()</b> values may not be correctly updated. For example <b>Solaris 1</b> claims in &quot;&lt;sys/rusage.h&gt;&quot; that the &quot;ixrss&quot; and the &quot;isrss&quot; fields are always zero. In <b>SunOS 5.5 and 5.6</b> the <b>getrusage()</b> leaves most of the fields zero and therefore <b>getrusage()</b> is not even used, instead of that the <b>/proc</b> interface is used. The mapping is not perfect: the &quot;maxrss&quot; field is really the <b>current</b> resident size instead of the maximum, the &quot;idrss&quot; is really the <b>current</b> heap size instead of the integral data, and the &quot;isrss&quot; is really the <b>current</b> stack size instead of the integral stack. The ixrss has no sensible counterpart at all so it stays zero.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 1995-2017 Jarkko Hietaniemi All Rights Reserved</p>
<p>This module free software; you can redistribute it and/or modify it under the terms of the Artistic License 2.0 or GNU Lesser General Public License 2.0. For more details, see the full text of the licenses at &lt;http://www.perlfoundation.org/artistic_license_2_0&gt;, and &lt;http://www.gnu.org/licenses/gpl-2.0.html&gt;.</p> <h2>AUTHOR</h2>
<p>Jarkko Hietaniemi, &quot;jhi@iki.fi&quot;</p>
