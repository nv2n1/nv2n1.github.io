---
title: "MPI_Finalize(3)"
name: "mpi_finalize"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_finalize/"
description: "MPI_Finalize – Terminates MPI execution environment"
---

<p>MPI_Finalize – Terminates MPI execution environment</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Finalize(void)</code></pre><h2>NOTES</h2>
<p>All processes must call this routine before exiting. The number of processes running <b>after</b> this routine is called is undefined; it is best not to perform much more than a <i>return rc</i> after calling <i>MPI_Finalize</i> .</p>

 <h2>THREAD AND SIGNAL SAFETY</h2>
<p>The MPI standard requires that <i>MPI_Finalize</i> be called <b>only</b> by the same thread that initialized MPI with either <i>MPI_Init</i> or <i>MPI_Init_thread</i> .</p>

 <h2>NOTES FOR FORTRAN</h2>
<p>All MPI routines in Fortran (except for <i>MPI_WTIME</i> and <i>MPI_WTICK</i> ) have an additional argument <i>ierr</i> at the end of the argument list. <i>ierr</i> is an integer and has the same meaning as the return value of the routine in C. In Fortran, MPI routines are subroutines, and are invoked with the <i>call</i> statement.</p>
<p>All MPI objects (e.g., <i>MPI_Datatype</i> , <i>MPI_Comm</i> ) are of type <i>INTEGER</i> in Fortran.</p>
 <h2>ERRORS</h2>
<p>All MPI routines (except <i>MPI_Wtime</i> and <i>MPI_Wtick</i> ) return an error value; C routines as the value of the function and Fortran routines in the last argument. Before the value is returned, the current MPI error handler is called. By default, this error handler aborts the MPI job. The error handler may be changed with <i>MPI_Comm_set_errhandler</i> (for communicators), <i>MPI_File_set_errhandler</i> (for files), and <i>MPI_Win_set_errhandler</i> (for RMA windows). The MPI-1 routine <i>MPI_Errhandler_set</i> may be used but its use is deprecated. The predefined error handler <i>MPI_ERRORS_RETURN</i> may be used to cause error values to be returned. Note that MPI does <b>not</b> guarantee that an MPI program can continue past an error; however, MPI implementations will attempt to continue whenever possible.</p>

<dl> 
<dt><b>MPI_SUCCESS</b></dt> 
<dd>- No error; MPI routine completed successfully.</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl>
