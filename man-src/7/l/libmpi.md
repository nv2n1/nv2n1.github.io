---
title: "libmpi(7)"
name: "libmpi"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libmpi/"
description: "libmpi – LAM/MPI implementation"
---

<p>libmpi – LAM/MPI implementation</p> <h2>DESCRIPTION</h2>
<p>LAM features a full implementation of Message Passing Interface (MPI) 1 standard with many features included from the MPI-2 standard.</p>
<p>Compliant applications are source code portable between LAM and any other implementation of MPI. In addition to meeting the standard in a high quality manner, LAM offers extensive monitoring capabilities to support debugging. Monitoring happens on two levels. LAM has the hooks to allow a snapshot of process and message status to be taken at any time during an application run. The status includes all aspects of synchronization plus datatype map / signature, communicator group membership and message contents. On the second level, the MPI library is instrumented to produce a cumulative record of communication, which can be visualized either at runtime or post-mortem.</p>
<p>LAM/MPI features the ability to change its underlying message transport mechanism, as well as pass tunable parameters to different components in LAM/MPI at run-time -- without the need to recompile or relink user MPI applications. This provides great flexibility for both developers of MPI software as well as researchers investigating MPI performance. This modual framework is called the System Services Interface (SSI), and is responsible for much of the back-end functionality in LAM/MPI.</p>
<p>Another strength of this MPI implementation is the movement of non-blocking communication requests, including those that result from buffered sends. This is the real challenge of implementing MPI; everything else is mostly a straight forward wrapping of an underlying communication mechanism. LAM allows messages to be buffered on the source end in any state of progression, including partially transmitted packets. This capability leads to great portability and robustness.</p> <h3>User Information</h3>
<p>Users are strongly encouraged to read the <i>LAM/MPI User's Guide</i> that is included with the LAM/MPI distribution, and is provided on the main LAM/MPI web site (<i>http://www.lam-mpi.org/</i>).</p> <h3>Up-to-Date Information</h3>
<p>The LAM home page can be found on the World Wide Web at: <i>http://www.lam-mpi.org/</i>. It should be consulted for the most current information about LAM, as well as updates, patches, etc.</p> <h3>MPI Communication</h3>
<p>The sophisticated message advancing engine at the heart of the MPI library uses only a handful of routines to drive the underlying communication system. Runtime flags decide which message passing engine module is used, so recompilation of user programs is not necessary.</p>
<p>The different message passing engines are commonly referred to as &quot;Request Progression Interface&quot; (RPI) modules. The LAM/MPI distribution includes multiple RPI modules; see the lamssi_rpi(7) man page for more details.</p>
<p>One notable module uses LAM's network message-passing subsystem, including its buffer daemon. In this &quot;daemon&quot; mode, LAM's extensive monitoring features are fully available. Although the &quot;daemon&quot; mode typically incurrs higher latency than the &quot;native&quot; RPI modules, applications that can utilize latency-hiding techniques may experience greater performance due to the daemon-mode's ability to exhibit true asynchronous message passing.</p> <h3>Guaranteed Envelope Resources</h3>
<p>Applications may fail, legitimately, on some implementations but not others due to an escape hatch in the MPI Standard called &quot;resource limitations&quot;. Most resources are managed locally and it is easy for an implementation to provide a helpful error code and/or message when a resource is exhausted. Buffer space for message envelopes is often a remote resource (as in LAM) which is difficult to manage. An overflow may not be reported (as in some other implementations) to the process that caused the overflow. Moreover, interpretation of the MPI guarantee on message progress may confuse the debugging of an application that actually died on envelope overflow.</p>
<p>LAM has a property called &quot;Guaranteed Envelope Resources&quot; (GER) which serves two purposes. It is a promise from the implementation to the application that a minimum amount of envelope buffering will be available to each process pair. Secondly, it ensures that the producer of messages that overflows this resource will be throttled or cited with an error as necessary.</p>
<p>A minimum GER is configured when LAM is built. The MPI library uses a protocol to ensure GER when running in daemon mode. The default C2C mode (TCP/IP) does not use a protocol, because process-pair protection is provided by TCP/IP itself. Errors are only reported to the receiving process in C2C mode. An option to <a href="/docs/linux/man/1-mpirun/">mpirun</a>(1) disables GER.</p> <h3>Input and Output</h3>
<p>The MPI standard does not specify standard I/O functionality. LAM does not interfere with the I/O capabilities of the underlying system but it does make special provisions for remote terminal I/O using the ANSI/POSIX routines. See <a href="/docs/linux/man/1-mpirun/">mpirun</a>(1) and tstdio(3).</p>
<p>LAM now includes the ROMIO distribution for MPI-2 file input and output. If ROMIO support is compiled into LAM, the functionality from Chapter 9 of the MPI-2 standard is provided.</p>
<p>ROMIO has some important limitations under LAM; the User's Guide in the LAM distribution should be consulted before writing MPI programs that use MPI I/O.</p> <h3>Dynamic Processes</h3>
<p>LAM includes an implementation of MPI-2 dynamic process creation.</p> <h2>LAM Extensions to MPI</h2> <h3>Debugging Aids</h3>
<p>LAM includes the MPI-2 functionality for naming opaque types. Support for the Etnus TotalView parallel debugger is also provided; see the User's Guide for more details.</p>
<p>Additionally, LAM provides the capability to launch non-MPI programs on remote nodes. This includes shell scripts, debuggers, etc. As long as an MPI program is eventually launched (as a child, grandchild, etc.), LAM can handle executing as many intermediate programs as necessary. This can greatly help debugging and logging of user programs.</p> <h3>Trace Generation</h3>
<p>To avoid being swamped with trace data from a long running application, LAM supplies collective operations to turn the tap on and off. See MPIL_Trace_on(2) and MPIL_Trace_off(2).</p> <h3>Asynchronous Signals</h3>
<p>LAM has an signal handling package which mirrors but does not interfere with POSIX signal handling. An MPI extension routine delivers a signal to a process. See MPIL_Signal(2).</p> <h2>SEE ALSO</h2> <h3>Overview of Commands and Libraries</h3>
<p>introu(1), introc(2), INTROF(2)</p> <h3>System Services Interface (SSI)</h3>
<p>lamssi(7), lamssi_boot(7), lamssi_coll(7), lamssi_rpi(7)</p> <h3>Starting / Stopping LAM</h3>
<p>recon(1), lamboot(1), lamhalt(1), lamnodes(1), lamwipe(1), tping(1), lamgrow(1), lamshrink(1)</p> <h3>Compiling MPI Applications</h3>
<p><a href="/docs/linux/man/1-mpicc/">mpicc</a>(1), <a href="/docs/linux/man/1-mpicc/">mpiCC</a>(1), <a href="/docs/linux/man/1-mpif77/">mpif77</a>(1)</p> <h3>Running MPI Applications</h3>
<p><a href="/docs/linux/man/1-mpirun/">mpirun</a>(1), lamclean(1)</p> <h3>Running Non-MPI Applications</h3>
<p>lamexec(1)</p> <h3>Monitoring MPI Applications</h3>
<p>mpitask(1)</p> <h3>Unloading MPI Trace Data</h3>
<p>lamtrace(1)</p> <h3>Reference Documents</h3>
<dl> 
<dt>&quot;LAM/MPI Installation Guide&quot;</dt> 
<dd>included in the LAM/MPI distribution and available on <i>http://www.lam-mpi.org/</i></dd> 
<dt>&quot;LAM/MPI User's Guide&quot;</dt> 
<dd>included in the LAM/MPI distribution and available on <i>http://www.lam-mpi.org/</i></dd> 
<dt>&quot;LAM Frequently Asked Questions&quot;</dt> 
<dd>at <i>http://www.lam-mpi.org/faq/</i></dd> 
<dt>&quot;MPI Primer / Developing with LAM&quot;, Ohio Supercomputer Center</dt> 
 
<dt>&quot;MPI: A Message-Passing Interface Standard&quot;, Message-Passing Interface Forum, version 1.1</dt> 
<dd>at <i>http://www.mpi-forum.org/</i></dd> 
<dt>&quot;MPI-2: Extensions to the Message Passing Interface&quot;, Message Passing Interface Forum, version 2.0</dt> 
<dd>at <i>http://www.mpi-forum.org/</i></dd>
</dl> <h3>MPI Quick Tutorials</h3>
<dl> 
<dt>&quot;LAM/MPI ND User Guide / Introduction&quot;</dt> 
 
<dt>&quot;MPI: It's Easy to Get Started&quot;</dt> 
 
<dt>&quot;MPI: Everyday Datatypes&quot;</dt> 
 
<dt>&quot;MPI: Everyday Collective Communication&quot;</dt> 
<dd>at <i>http://www.lam-mpi.org/mpi/tutorials/lam/</i></dd>
</dl> <h3>Guaranteed Envelope Resources</h3>
<dl> 
<dt>&quot;Robust MPI Message Delivery Through Guaranteed Resources&quot;,</dt> 
<dd>MPI Developer's Conference, 1995</dd>
</dl>
