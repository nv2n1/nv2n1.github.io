---
title: "lamd(1)"
name: "lamd"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lamd/"
description: "LAM – introduction to Local Area Multicomputer (LAM)"
---

<p>LAM – introduction to Local Area Multicomputer (LAM)</p> <h2>DESCRIPTION</h2>
<p>LAM is an MPI programming environment and development system for a message-passing parallel machine constituted with heterogeneous UNIX computers on a network. With LAM, a dedicated cluster or an existing network computing infrastructure can act as one parallel computer solving one compute-intensive problem. LAM emphasizes productivity in the application development cycle with extensive control and monitoring functionality. The user can easily debug the common errors in parallel programming and is well equipped to diagnose more difficult problems.</p>
<p>LAM features a full implementation of the MPI communication standard, with the exception that the MPI_CANCEL function will not properly cancel messages that have been sent.</p> <h3>User Information</h3>
<p>Users are strongly encouraged to read the <i>LAM/MPI User's Guide</i> that is included with the LAM/MPI distribution, and is provided on the main LAM/MPI web site (<i>http://www.lam-mpi.org/</i>).</p> <h3>Up-to-Date Information</h3>
<p>The LAM home page can be found on the World Wide Web at: <i>http://www.lam-mpi.org/</i>. It should be consulted for the most current information about LAM, as well as updates, patches, etc.</p> <h2>SEE ALSO</h2> <h3>Overview of Commands and Libraries</h3>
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
<dd>at <i>http://www.lam-mpi.org/mpi/tutorials/lam/</i></dd> 
<dt>&quot;MPI: It's Easy to Get Started&quot;</dt> 
 
<dt>&quot;MPI: Everyday Datatypes&quot;</dt> 
 
<dt>&quot;MPI: Everyday Collective Communication&quot;</dt> 

</dl> <h3>Guaranteed Envelope Resources</h3>
<p>&quot;Robust MPI Message Delivery Through Guaranteed Resources&quot;, MPI Developer's Conference, 1995</p>
