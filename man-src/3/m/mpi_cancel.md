---
title: "MPI_Cancel(3)"
name: "mpi_cancel"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_cancel/"
description: "MPI_Cancel – Cancels a communication request"
---

<p>MPI_Cancel – Cancels a communication request</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Cancel(MPI_Request *request)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>request</b></dt> 
<dd>- communication request (handle)  </dd>
</dl> <h2>NOTES</h2>
<p>The primary expected use of <i>MPI_Cancel</i> is in multi-buffering schemes, where speculative <i>MPI_Irecvs</i> are made. When the computation completes, some of these receive requests may remain; using <i>MPI_Cancel</i> allows the user to cancel these unsatisfied requests.</p>
<p>Cancelling a send operation is much more difficult, in large part because the send will usually be at least partially complete (the information on the tag, size, and source are usually sent immediately to the destination). Users are advised that cancelling a send, while a local operation (as defined by the MPI standard), is likely to be expensive (usually generating one or more internal messages).</p>
 <h2>NULL HANDLES</h2>
<p>The MPI 1.1 specification, in the section on opaque objects, explicitly disallows freeing a null communicator. The text from the standard is:</p>
<pre>A null handle argument is an erroneous IN argument in MPI calls, unless an
exception is explicitly stated in the text that defines the function. Such
exception is allowed for handles to request objects in Wait and Test calls
(sections Communication Completion and Multiple Completions ). Otherwise, a
null handle can only be passed to a function that allocates a new object and
returns a reference to it in the handle.</pre>

 <h2>THREAD AND INTERRUPT SAFETY</h2>
<p>This routine is thread-safe. This means that this routine may be safely used by multiple threads without the need for any user-provided thread locks. However, the routine is not interrupt safe. Typically, this is due to the use of memory allocation routines such as <i>malloc</i> or other non-MPICH runtime routines that are themselves not interrupt-safe.</p>
 <h2>NOTES FOR FORTRAN</h2>
<p>All MPI routines in Fortran (except for <i>MPI_WTIME</i> and <i>MPI_WTICK</i> ) have an additional argument <i>ierr</i> at the end of the argument list. <i>ierr</i> is an integer and has the same meaning as the return value of the routine in C. In Fortran, MPI routines are subroutines, and are invoked with the <i>call</i> statement.</p>
<p>All MPI objects (e.g., <i>MPI_Datatype</i> , <i>MPI_Comm</i> ) are of type <i>INTEGER</i> in Fortran.</p>
 <h2>ERRORS</h2>
<p>All MPI routines (except <i>MPI_Wtime</i> and <i>MPI_Wtick</i> ) return an error value; C routines as the value of the function and Fortran routines in the last argument. Before the value is returned, the current MPI error handler is called. By default, this error handler aborts the MPI job. The error handler may be changed with <i>MPI_Comm_set_errhandler</i> (for communicators), <i>MPI_File_set_errhandler</i> (for files), and <i>MPI_Win_set_errhandler</i> (for RMA windows). The MPI-1 routine <i>MPI_Errhandler_set</i> may be used but its use is deprecated. The predefined error handler <i>MPI_ERRORS_RETURN</i> may be used to cause error values to be returned. Note that MPI does <b>not</b> guarantee that an MPI program can continue past an error; however, MPI implementations will attempt to continue whenever possible.</p>

<dl> 
<dt><b>MPI_SUCCESS</b></dt> 
<dd>- No error; MPI routine completed successfully.</dd> 
<dt><b>MPI_ERR_REQUEST</b></dt> 
<dd>- Invalid <i>MPI_Request</i> . Either null or, in the case of a <i>MPI_Start</i> or <i>MPI_Startall</i> , not a persistent request.</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl>
