---
title: "MPI_Request_free(3)"
name: "mpi_request_free"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_request_free/"
description: "MPI_Request_free – Frees a communication request object"
---

<p>MPI_Request_free – Frees a communication request object</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Request_free(MPI_Request *request)</code></pre><h2>INPUT/OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>request</b></dt> 
<dd>- communication request (handle)  </dd>
</dl> <h2>NOTES</h2>
<p>This routine is normally used to free inactive persistent requests created with either <i>MPI_Recv_init</i> or <i>MPI_Send_init</i> and friends. It <b>is</b> also permissible to free an active request. However, once freed, the request can no longer be used in a wait or test routine (e.g., <i>MPI_Wait</i> ) to determine completion.</p>
<p>This routine may also be used to free a non-persistent requests such as those created with <i>MPI_Irecv</i> or <i>MPI_Isend</i> and friends. Like active persistent requests, once freed, the request can no longer be used with test/wait routines to determine completion.</p>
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
</dl> <h2>SEE ALSO</h2>
<p>MPI_Isend, MPI_Irecv, MPI_Issend, MPI_Ibsend, MPI_Irsend, MPI_Recv_init, MPI_Send_init, MPI_Ssend_init, MPI_Rsend_init, MPI_Wait, MPI_Test, MPI_Waitall, MPI_Waitany, MPI_Waitsome, MPI_Testall, MPI_Testany, MPI_Testsome</p>
