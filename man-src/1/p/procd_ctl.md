---

title: "procd_ctl(1)"
name: "procd_ctl"
section: "1"
letter: "p"
url: "/docs/linux/man/1-procd_ctl/"
description: "procd_ctl – HTCondor Manual"
---

<p>procd_ctl – HTCondor Manual</p>
<p>command line interface to the <i>condor_procd</i></p>
 <h2>SYNOPSIS</h2>
<p>procd_ctl -h</p><p>procd_ctl -A address-file [command ]</p><h2>DESCRIPTION</h2>
<p>This is a programmatic interface to the <i>condor_procd</i> daemon. It may be used to cause the <i>condor_procd</i> to do anything that the <i>condor_procd</i> is capable of doing, such as tracking and managing process families.</p>
<p>This is a program only available for the Linux ports of HTCondor.</p>
<p>The <b>-h</b> option prints out usage information and exits. The <i>address-file</i> specification within the <b>-A</b> argument specifies the path and file name of the address file which the named pipe clients must use to speak with the <i>condor_procd</i>.</p>
<p>One command is given to the <i>condor_procd</i>. The choices for the command are defined by the Options.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>TRACK_BY_ASSOCIATED_GID</b> <i>GID</i> [<i>PID</i> ]</dt> 
<dd>Use the specified <i>GID</i> to track the specified family rooted at <i>PID</i>. If the optional <i>PID</i> is not specified, then the PID used is the one given or assumed by <i>condor_procd</i>.</dd> 
<dt><b>GET_USAGE</b> [<i>PID</i> ]</dt> 
<dd>Get the total usage information about the PID family at <i>PID</i>. If the optional <i>PID</i> is not specified, then the PID used is the one given or assumed by <i>condor_procd</i>.</dd> 
<dt><b>DUMP</b> [<i>PID</i> ]</dt> 
<dd>Print out information about both the root <i>PID</i> being watched and the tree of processes under this root <i>PID</i>. If the optional <i>PID</i> is not specified, then the PID used is the one given or assumed by <i>condor_procd</i>.</dd> 
<dt><b>LIST</b> [<i>PID</i> ]</dt> 
<dd>With no <i>PID</i> given, print out information about all the watched processes. If the optional <i>PID</i> is specified, print out information about the process specified by <i>PID</i> and all its child processes.</dd> 
<dt><b>SIGNAL_PROCESS</b> <i>signal</i> [<i>PID</i> ]</dt> 
<dd>Send the <i>signal</i> to the process specified by <i>PID</i>. If the optional <i>PID</i> is not specified, then the PID used is the one given or assumed by <i>condor_procd</i>.</dd> 
<dt><b>SUSPEND_FAMILY</b> <i>PID</i></dt> 
<dd>Suspend the process family rooted at <i>PID</i>.</dd> 
<dt><b>CONTINUE_FAMILY</b> <i>PID</i></dt> 
<dd>Continue execution of the process family rooted at <i>PID</i>.</dd> 
<dt><b>KILL_FAMILY</b> <i>PID</i></dt> 
<dd>Kill the process family rooted at <i>PID</i>.</dd> 
<dt><b>UNREGISTER_FAMILY</b> <i>PID</i></dt> 
<dd>Stop tracking the process family rooted at <i>PID</i>.</dd> 
<dt><b>SNAPSHOT</b></dt> 
<dd>Perform a snapshot of the tracked family tree.</dd> 
<dt><b>QUIT</b></dt> 
<dd>Disconnect from the <i>condor_procd</i> and exit.</dd>
</dl>
<h2>GENERAL REMARKS</h2>
<p>This program may be used in a standalone mode, independent of HTCondor, to track process families. The programs <i>procd_ctl</i> and <i>gidd_alloc</i> are used with the <i>condor_procd</i> in standalone mode to interact with the daemon and inquire about certain state of running processes on the machine, respectively.</p> <h2>EXIT STATUS</h2>
<p><i>procd_ctl</i> will exit with a status value of 0 (zero) upon success, and it will exit with the value 1 (one) upon failure.</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
