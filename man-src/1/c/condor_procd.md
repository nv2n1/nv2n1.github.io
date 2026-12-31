---

title: "condor_procd(1)"
name: "condor_procd"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_procd/"
description: "Track and manage process families"
---

<p>condor_procd – HTCondor Manual</p>
<p>Track and manage process families</p>
 <h2>SYNOPSIS</h2>
<p>condor_procd -h</p><p>condor_procd -A address-file [options ]</p><h2>DESCRIPTION</h2>
<p><i>condor_procd</i> tracks and manages process families on behalf of the HTCondor daemons. It may track families of PIDs via relationships such as: direct parent/child, environment variables, UID, and supplementary group IDs. Management of the PID families include</p> <ul> <li>registering new families or new members of existing families</li> <li>getting usage information</li> <li>signaling families for operations such as suspension, continuing, or killing the family</li> <li>getting a snapshot of the tree of families</li>
</ul><p>In a regular HTCondor installation, this program is not intended to be used or executed by any human.</p>
<p>The required argument, <b>-A</b> <i>address-file</i>, is the path and file name of the address file which is the named pipe that clients must use to speak with the <i>condor_procd</i>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h</b></dt> 
<dd>Print out usage information and exit.</dd> 
<dt><b>-D</b></dt> 
<dd>Wait for the debugger. Initially sleep 30 seconds before beginning normal function.</dd> 
<dt><b>-C</b> <i>principal</i></dt> 
<dd>The <i>principal</i> is the UID of the owner of the named pipe that clients must use to speak to the <i>condor_procd</i>.</dd> 
<dt><b>-L</b> <i>log-file</i></dt> 
<dd>A file the <i>condor_procd</i> will use to write logging information.</dd> 
<dt><b>-E</b></dt> 
<dd>When specified, another tool such as the <i>procd_ctl</i> tool must allocate the GID associated with a process. When this option is not specified, the <i>condor_procd</i> will allocate the GID itself.</dd> 
<dt><b>-P</b> <i>PID</i></dt> 
<dd>If not specified, the <i>condor_procd</i> will use the <i>condor_procd</i> 's parent, which may not be PID 1 on Unix, as the parent of the <i>condor_procd</i> and the root of the tracking family. When not specified, if the <i>condor_procd</i> 's parent PID dies, the <i>condor_procd</i> exits. When specified, the <i>condor_procd</i> will track this <i>PID</i> family in question and not also exit if the PID exits.</dd> 
<dt><b>-S</b> <i>seconds</i></dt> 
<dd>The maximum number of seconds the <i>condor_procd</i> will wait between taking snapshots of the tree of families. Different clients to the <i>condor_procd</i> can specify different snapshot times. The quickest snapshot time is the one performed by the <i>condor_procd</i>. When this option is not specified, a default value of 60 seconds is used.</dd> 
<dt><b>-G</b> <i>min-gid max-gid</i></dt> 
<dd>If the <b>-E</b> option is not specified, then track process families using a self-allocated, free GID out of the inclusive range specified by <i>min-gid</i> and <i>max-gid</i>. This means that if a new process shows up using a previously known GID, the new process will automatically associate into the process family assigned that GID. If the <b>-E</b> option is specified, then instead of self-allocating the GID, the <i>procd_ctl</i> tool must be used to associate the GID with the PID root of the family. The associated GID must still be in the range specified. This is a Linux-only feature.</dd> 
<dt><b>-K</b> <i>windows-softkill-binary</i></dt> 
<dd>This is the path and executable name of the <i>condor_softkill.exe</i> binary. It is used to send softkill signals to process families. This is a Windows-only feature.</dd>
</dl>
<h2>DEALING WITH SHORT READS</h2>
<p>For unknown reasons, on Linux, attemps to read the list of PIDs from the /proc filesystem do not always return all of the PIDs on the system. The <i>condor_procd</i> attempts to detect when this occurs, using two methods.</p>
<p>If the list of PIDs does not include PID 1, the <i>condor_procd</i>'s own PID, or the PID of the <i>condor_procd</i>'s parent (which may be PID 1), then the list must be incomplete, and the <i>condor_procd</i> immediately retries the read.</p>
<p>Additionally, the <i>condor_procd</i> compares the number of PIDs it just read to the number of PIDs from the last time it (successfully) checked. If the number is too much smaller, it immediately retries. The default threshold is 0.90, meaning that if the current read has 90% or fewer of the last read's PIDs, it's considered invalid. In our testing, this threshold was met by roughly 1 in 4000 reads, but successfully detected all real short reads. If you need to adjust the threshold, you may do so by setting the environment variable _CONDOR_PROCAPI_RETRY_FRACTION. (In the normal case, simply have it in the environment when the <i>condor_master</i> starts up.)</p>
<p>If a retried read is incomplete (according to either method), the <i>condor_procd</i> returns the results of the previous read.</p> <h2>GENERAL REMARKS</h2>
<p>This program may be used in a stand alone mode, independent of HTCondor, to track process families. The programs <i>procd_ctl</i> and <i>gidd_alloc</i> are used with the <i>condor_procd</i> in stand alone mode to interact with the daemon and to inquire about certain state of running processes on the machine, respectively.</p> <h2>EXIT STATUS</h2>
<p><i>condor_procd</i> will exit with a status value of 0 (zero) upon success, and it will exit with the value 1 (one) upon failure.</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
