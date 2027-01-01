---
title: "memtester(8)"
name: "memtester"
section: "8"
letter: "m"
url: "/docs/linux/man/8-memtester/"
description: "memtester – stress test to find memory subsystem faults."
---

<p>memtester – stress test to find memory subsystem faults.</p> <h2>SYNOPSIS</h2>
<pre><code>memtester [-p PHYSADDR [-d DEVICE] [-u]] &lt;MEMORY&gt; [ITERATIONS]</code></pre><h2>DESCRIPTION</h2>
<p>memtester is an effective userspace tester for stress-testing the memory subsystem. It is very effective at finding intermittent and non-deterministic faults. Note that problems in other hardware areas (overheating CPU, out-of-specification power supply, etc.) can cause intermittent memory faults, so it is still up to you to determine where the fault lies through normal hardware diagnostic procedures; memtester just helps you determine whether a problem exists.</p>
<p>memtester will <a href="/docs/linux/man/3-malloc/">malloc</a>(3) the amount of memory specified, if possible. If this fails, it will decrease the amount of memory requested until it succeeds. It will then attempt to <a href="/docs/linux/man/3-mlock/">mlock</a>(3) this memory; if it cannot do so, testing will be slower and much less effective. Run memtester as root so that it can mlock the memory it tests.</p>
<p>Note that the maximum amount of memory that memtester can test will be less than the total amount of memory installed in the system; the operating system, libraries, and other system limits take some of the available memory. memtester is also limited to the amount of memory available to a single process; for example, on 32-bit machines with more than 4GB of memory, memtester is still limited to less than 4GB.</p>
<p>Note that it is up to you to know how much memory you can safely allocate for testing. If you attempt to allocate more memory than is available, memtester should figure that out, reduce the amount slightly, and try again. However, this can lead to memtester successfully allocating and mlocking essentially all free memory on the system -- if other programs are running, this can lead to excessive swapping and slowing the system down to the point that it is difficult to use. If the system allows allocation of more memory than is actually available (overcommit), it may lead to a deadlock, where the system halts. If the system has an out-of-memory process killer (like Linux), memtester or another process may be killed by the OOM killer.</p>
<p>So choose wisely.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-p <i>PHYSADDR</i></dt> 
<dd>tells memtester to test a specific region of memory starting at physical address PHYSADDR (given in hex), by <a href="/docs/linux/man/2-mmap/">mmap</a>(2)ing a device specified by the -d option (below, or /dev/mem by default). This is mostly of use to hardware developers, for testing memory-mapped I/O devices and similar. Note that the memory region will be overwritten during testing, so it is not safe to specify memory which is allocated for the system or for other applications; doing so will cause them to crash. If you absolutely must test a particular region of actual physical memory, arrange to have that memory allocated by your test software, and hold it in this allocated state, then run memtester on it with this option.</dd> 
<dt>-d <i>DEVICE</i></dt> 
<dd>specifies the device to open with the -p option above. If not supplied, /dev/mem is the default.</dd> 
<dt>-u</dt> 
<dd>causes memtester to open the device specified by the -d option above without the O_SYNC flag, which causes the system to use uncached memory semantics on some systems.</dd> 
<dt><i>MEMORY</i></dt> 
<dd>the amount of memory to allocate and test, in megabytes by default. You can include a suffix of B, K, M, or G to indicate bytes, kilobytes, megabytes, or gigabytes respectively.</dd> 
<dt><i>ITERATIONS</i></dt> 
<dd>(optional) number of loops to iterate through. Default is infinite.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>If the environment variable MEMTESTER_TEST_MASK is set, memtester treats the value as a bitmask of which tests (other than the stuck address test) to run. The value can be specified in decimal, in octal (with a leading 0), or in hexadecimal (with a leading 0x). The specific bit values corresponding to particular tests may change from release to release; consult the list of tests in the source for the appropriate index values for the version of memtester you are running. Note that skipping some tests will reduce the time it takes for memtester to run, but also reduce memtester's effectiveness.</p> <h2>NOTE</h2>
<p>memtester must be run with root privileges to <a href="/docs/linux/man/3-mlock/">mlock</a>(3) its pages. Testing memory without locking the pages in place is mostly pointless and slow.</p> <h2>EXIT CODE</h2>
<p>memtester's exit code is 0 when everything works properly. Otherwise, it is the logical OR of the following values:</p>
<dl> 
<dt>x01</dt> 
<dd>error allocating or locking memory, or invocation error</dd> 
<dt>x02</dt> 
<dd>error during stuck address test</dd> 
<dt>x04</dt> 
<dd>error during one of the other tests</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Charles Cazabon.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;charlesc-memtester-bugs@pyropus.ca&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2024 Charles Cazabon <br/> This is free software; see the file COPYING for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
