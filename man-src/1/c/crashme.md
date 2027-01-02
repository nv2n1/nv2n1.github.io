---
title: "crashme(1)"
name: "crashme"
section: "1"
letter: "c"
url: "/docs/linux/man/1-crashme/"
description: "crashme – test operating environment software robustness"
---

<p>crashme – test operating environment software robustness</p> <h2>SYNOPSIS</h2>
<pre><code>crashme [NBYTES] [SRAND] [NTRYS] [NSUB] [VERBOSE]</code></pre><h2>DESCRIPTION</h2>
<p><i>crashme</i> is a very simple program that tests the operating environment's robustness by invoking random data as if it were a procedure. The standard signals are caught and handled with a setjmp back to a loop which will try again to produce a fault by executing random data. Some people call this stress testing.</p>
 <h3>COMMAND LINE OPTIONS</h3>
<dl> 
<dt><b>[NBYTES]</b></dt> 
<dd>The <i>[NBYTES]</i> should be an integer, specifying the size of the random data string in bytes. If given negative then the bytes are printed instead of being executed. If given with an explicit plus sign then the storage for the bytes is freshly malloc'ed each time. This can have an effect on machines with separate I and D cache mechanisms. The argument can also have a dot in it, X.Y, in which case Y is a increment for a pointer into the random data. The buffer is recalculated only when the pointer gets near the end of the data. <p>The are two magic values for <i>[NBYTES]</i> : A value of 81920 avoids malloc and returns a pointer to static data. This makes the operation of crashme more repeatable on architectures where malloc is designed to return unpredictable locations. A value of 1025 avoids a call that sets the protection of the data to READ+WRITE+EXEC.</p>  </dd> 
<dt><b>[SRAND]</b></dt> 
<dd>The <i>[SRAND]</i> is an input seed to the random number generator, passed to srand.</dd> 
<dt><b>[NTRIES]</b></dt> 
<dd>The <i>[NTRIES]</i> is how many times to loop before exiting normally from the program.</dd> 
<dt><b>[NSUB]</b></dt> 
<dd>The <i>[NSUB]</i> is optional, the number of vfork subprocesses running all at once. If negative run one after another. If given as a time hrs:mns:scs (hours, minutes, seconds) then one subprocess will be run to completion, followed by another, until the time limit has been reached. If this argument is given as the empty string or . then it is ignored. <p>When in sequential-subprocess mode there is a 30 second time limit on each subprocess. This is to allow the instruction-set-space random walk to continue when a process bashes itself into an infinite loop. For example, the ntrys can be bashed to a very large number with nbytes bashed to zero. (10 second limit on Windows NT).</p> <p>The SRAND argument is incremented by one for each subprocess.</p>  </dd> 
<dt><b>[VERBOSE]</b></dt> 
<dd>The <i>[VERBOSE]</i> arg is optional. 0 is the least verbose, 5 the most.  </dd>
</dl> <h3>ENVIRONMENT VARIABLES</h3>
<dl> 
<dt><b>CRASHLOG</b></dt> 
<dd>The <i>CRASHLOG</i> is the name of the file which the parent process opens in write mode and all child processes open in append mode. There is frequent flushing of the file but no locking, so the output may be interleaved. If the operating system crashes then this file might provide a short-cut to a more resent random number seed sequence to allow for quicker finding of the special case that caused the crash.  </dd> 
<dt><b>CRASHPRNG</b></dt> 
<dd>The <i>CRASHPRNG</i> can be set to RAND to use the system-provided rand function, or MT to use the Mersenne twister (default) as coded by Takuji Nishimura and Makoto Matsumoto, or VNSQ to use the author's kludge interpretation of Von Neumann's middle-square method.   </dd>
</dl> <h2>EXAMPLE</h2>
<p>This is a suggested test, to run it for a least an hour.</p>
<p>crashme +2000 666 100 1:00:00</p>
 <h2>FILES</h2>
<p>crashme.c</p> <h2>DIAGNOSTICS</h2>
<p>When a signal is caught the number and nature of the signal is indicated. Setting the environment variable CRASHLOG will cause each subprocess to record the arguments it was given.</p> <h2>BUGS</h2>
<p>Not all signals are caught, and the state of the user program/process environment can be sufficiently damaged such that the program terminates before going through all [NTRIES] operations.</p>
<p>If the architecture uses some kind of procedure descriptor but no special code has been not been added to castaway() in crashme.c then the stress test will not be as potent as it would otherwise be.</p>
<p>Beware: This program can crash your computer if the operating system or hardware of same is buggy. User data may be lost.</p> <h2>AUTHOR</h2>
<p>George J Carrette. GJC@alum.mit.edu http://people.delphiforums.com/gjc/crashme.html http://crashme.codeplex.com/</p> <h2>VERSION</h2>
<p>2.8.5 6-AUG-2014</p>
