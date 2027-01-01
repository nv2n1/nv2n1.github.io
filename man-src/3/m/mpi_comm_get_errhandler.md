---
title: "MPI_Comm_get_errhandler(3)"
name: "mpi_comm_get_errhandler"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_comm_get_errhandler/"
description: "MPI_Comm_get_errhandler – Get the error handler attached to a communicator"
---

<p>MPI_Comm_get_errhandler – Get the error handler attached to a communicator</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Comm_get_errhandler(MPI_Comm comm, MPI_Errhandler *errhandler)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>comm</b></dt> 
<dd>- communicator (handle)  </dd>
</dl> <h2>OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>errhandler</b></dt> 
<dd>- error handler currently associated with communicator (handle)  </dd>
</dl> <h2>NOTE ON IMPLEMENTATION</h2>
<p>The MPI Standard was unclear on whether this routine required the user to call <i>MPI_Errhandler_free</i> once for each call made to this routine in order to free the error handler. After some debate, the MPI Forum added an explicit statement that users are required to call <i>MPI_Errhandler_free</i> when the return value from this routine is no longer needed. This behavior is similar to the other MPI routines for getting objects; for example, <i>MPI_Comm_group</i> requires that the user call <i>MPI_Group_free</i> when the group returned by <i>MPI_Comm_group</i> is no longer needed.</p>

 <h2>THREAD AND INTERRUPT SAFETY</h2>
<p>This routine is thread and interrupt safe only if no MPI routine that updates or frees the same MPI object may be called concurrently with this routine.</p>
<p>The MPI standard defined a thread-safe interface but this does not mean that all routines may be called without any thread locks. For example, two threads must not attempt to change the contents of the same <i>MPI_Info</i> object concurrently. The user is responsible in this case for using some mechanism, such as thread locks, to ensure that only one thread at a time makes use of this routine.</p>

 <h2>NOTES FOR FORTRAN</h2>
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
</dl>
