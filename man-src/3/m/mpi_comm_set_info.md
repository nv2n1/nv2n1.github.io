---
title: "MPI_Comm_set_info(3)"
name: "mpi_comm_set_info"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_comm_set_info/"
description: "MPI_Comm_set_info – Set new values for the hints of the communicator associated with comm"
---

<p>MPI_Comm_set_info – Set new values for the hints of the communicator associated with comm</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Comm_set_info(MPI_Comm comm, MPI_Info info)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>comm</b></dt> 
<dd>- communicator (handle)</dd> 
<dt><b>info</b></dt> 
<dd>- info object (handle)  </dd>
</dl> <h2>NOTES</h2>
<p>The call is collective on the group of comm. The info object may be different on each process, but any info entries that an implementation requires to be the same on all processes must appear with the same value in each process <i>info object.</i></p>
 <h2>INFO HINTS</h2>
<dl> 
<dt><b>mpi_assert_no_any_tag</b></dt> 
<dd>- boolean, default = false. If set to true, user promises that MPI_ANY_TAG will not be used with the communicator. This potentially allows MPICH to treat messages with different tags independent and seek to improve performance, e.g. by employ multiple network context.</dd> 
<dt><b>mpi_assert_no_any_source</b></dt> 
<dd>- boolean, default = false. If set to true, user promises that MPI_ANY_SOURCE will not be used with the communicator. This potentially allows MPICH to treat messages send to different ranks or receive from different ranks independent and seek to improve performance, e.g. by employ multiple network context.</dd> 
<dt><b>mpi_assert_exact_length</b></dt> 
<dd>- boolean, default = false. If set to true, user promises that the lengths of messages received by the process will always equal to the size of the corresponding receive buffers.</dd> 
<dt><b>mpi_assert_allow_overtaking</b></dt> 
<dd>- boolean, default = false. If set to true, user asserts that send operations are not required to be matched at the receiver in the order in which the send operations were performed by the sender, and receive operations are not required to be matched in the order in which they were performed by the receivers.</dd> 
<dt><b>mpi_assert_strict_persistent_collective_ordering</b></dt> 
<dd>- boolean, default = false. If set to true, then the implementation may assume that all the persistent collective operations are started in the same order across all MPI processes in the group of the communicator. It is required that if this assertion is made on one member of the communicator s group, then it must be made on all members of that communicator <i>s group with the same value.</i>  </dd>
</dl> <h2>THREAD AND INTERRUPT SAFETY</h2>
<p>This routine is thread-safe. This means that this routine may be safely used by multiple threads without the need for any user-provided thread locks. However, the routine is not interrupt safe. Typically, this is due to the use of memory allocation routines such as malloc <i>or other non-MPICH runtime routines that are themselves not interrupt-safe.</i></p>
 <h2>NOTES FOR FORTRAN</h2>
<p>All MPI routines in Fortran (except for MPI_WTIME <i>and</i> MPI_WTICK <i>) have</i> an additional argument ierr <i>at the end of the argument list.</i> ierr <i>is an integer and has the same meaning as the return value of the routine</i> in C. In Fortran, MPI routines are subroutines, and are invoked with the call <i>statement.</i></p>
<p>All MPI objects (e.g., MPI_Datatype <i>,</i> MPI_Comm <i>) are of type</i> INTEGER <i>in Fortran.</i></p>
 <h2>ERRORS</h2>
<p>All MPI routines (except MPI_Wtime <i>and</i> MPI_Wtick <i>) return an error value;</i> C routines as the value of the function and Fortran routines in the last argument. Before the value is returned, the current MPI error handler is called. By default, this error handler aborts the MPI job. The error handler may be changed with MPI_Comm_set_errhandler <i>(for communicators),</i> MPI_File_set_errhandler <i>(for files), and</i> MPI_Win_set_errhandler <i>(for</i> RMA windows). The MPI-1 routine MPI_Errhandler_set <i>may be used but</i> its use is deprecated. The predefined error handler MPI_ERRORS_RETURN <i>may be used to cause error values to be returned.</i> Note that MPI does <b>not</b> guarantee that an MPI program can continue past an error; however, MPI implementations will attempt to continue whenever possible.</p>

<dl> 
<dt><b>MPI_SUCCESS</b></dt> 
<dd>- No error; MPI routine completed successfully.</dd> 
<dt><b>MPI_ERR_COMM</b></dt> 
<dd>- Invalid communicator. A common error is to use a null communicator in a call (not even allowed in MPI_Comm_rank <i>).</i></dd> 
<dt><b>MPI_ERR_INFO</b></dt> 
<dd>- Invalid Info</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use MPI_Error_string <i>to get more information</i> about this error code.  </dd>
</dl>
