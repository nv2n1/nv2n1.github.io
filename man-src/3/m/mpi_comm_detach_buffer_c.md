---
title: "MPI_Comm_detach_buffer_c(3)"
name: "mpi_comm_detach_buffer_c"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_comm_detach_buffer_c/"
description: "MPI_Comm_detach_buffer – Removes an existing buffer (for use in MPI_Bsend etc) in the communicator"
---

<p>MPI_Comm_detach_buffer – Removes an existing buffer (for use in MPI_Bsend etc) in the communicator</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Comm_detach_buffer(MPI_Comm comm, void *buffer_addr, int *size)
int MPI_Comm_detach_buffer_c(MPI_Comm comm, void *buffer_addr, MPI_Count *size)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>comm</b></dt> 
<dd>- communicator (handle)  </dd>
</dl> <h2>OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>buffer_addr</b></dt> 
<dd>- initial buffer address (choice)</dd> 
<dt><b>size</b></dt> 
<dd>- buffer size, in bytes (integer)  </dd>
</dl> <h2>NOTES FOR FORTRAN</h2>
<p>All MPI routines in Fortran (except for <i>MPI_WTIME</i> and <i>MPI_WTICK</i> ) have an additional argument <i>ierr</i> at the end of the argument list. <i>ierr</i> is an integer and has the same meaning as the return value of the routine in C. In Fortran, MPI routines are subroutines, and are invoked with the <i>call</i> statement.</p>
<p>All MPI objects (e.g., <i>MPI_Datatype</i> , <i>MPI_Comm</i> ) are of type <i>INTEGER</i> in Fortran.</p>
 <h2>ERRORS</h2>
<p>All MPI routines (except <i>MPI_Wtime</i> and <i>MPI_Wtick</i> ) return an error value; C routines as the value of the function and Fortran routines in the last argument. Before the value is returned, the current MPI error handler is called. By default, this error handler aborts the MPI job. The error handler may be changed with <i>MPI_Comm_set_errhandler</i> (for communicators), <i>MPI_File_set_errhandler</i> (for files), and <i>MPI_Win_set_errhandler</i> (for RMA windows). The MPI-1 routine <i>MPI_Errhandler_set</i> may be used but its use is deprecated. The predefined error handler <i>MPI_ERRORS_RETURN</i> may be used to cause error values to be returned. Note that MPI does <b>not</b> guarantee that an MPI program can continue past an error; however, MPI implementations will attempt to continue whenever possible.</p>

<dl> 
<dt><b>MPI_SUCCESS</b></dt> 
<dd>- No error; MPI routine completed successfully.</dd> 
<dt><b>MPI_ERR_ARG</b></dt> 
<dd>- Invalid argument. Some argument is invalid and is not identified by a specific error class (e.g., <i>MPI_ERR_RANK</i> ).</dd> 
<dt><b>MPI_ERR_COMM</b></dt> 
<dd>- Invalid communicator. A common error is to use a null communicator in a call (not even allowed in <i>MPI_Comm_rank</i> ).</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>MPI_Comm_attach_buffer, MPI_Bsend</p>
