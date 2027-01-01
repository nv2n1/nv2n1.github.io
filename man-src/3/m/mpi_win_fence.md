---
title: "MPI_Win_fence(3)"
name: "mpi_win_fence"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_win_fence/"
description: "MPI_Win_fence – Perform an MPI fence synchronization on a MPI window"
---

<p>MPI_Win_fence – Perform an MPI fence synchronization on a MPI window</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Win_fence(int assert, MPI_Win win)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>assert</b></dt> 
<dd>- program assertion (integer)</dd> 
<dt><b>win</b></dt> 
<dd>- window object (handle)  </dd>
</dl> <h2>NOTES</h2>
<p>The <i>assert</i> argument is used to indicate special conditions for the fence that an implementation may use to optimize the <i>MPI_Win_fence</i> operation. The value zero is always correct. Other assertion values may be or'ed together. Assertions that are valid for <i>MPI_Win_fence</i> are:</p>

<dl> 
<dt><b>MPI_MODE_NOSTORE</b></dt> 
<dd>- the local window was not updated by local stores (or local get or receive calls) since last synchronization.</dd> 
<dt><b>MPI_MODE_NOPUT</b></dt> 
<dd>- the local window will not be updated by put or accumulate calls after the fence call, until the ensuing (fence) synchronization.</dd> 
<dt><b>MPI_MODE_NOPRECEDE</b></dt> 
<dd>- the fence does not complete any sequence of locally issued RMA calls. If this assertion is given by any process in the window group, then it must be given by all processes in the group.</dd> 
<dt><b>MPI_MODE_NOSUCCEED</b></dt> 
<dd>- the fence does not start any sequence of locally issued RMA calls. If the assertion is given by any process in the window group, then it must be given by all processes in the group.  </dd>
</dl> <h2>THREAD AND INTERRUPT SAFETY</h2>
<p>This routine is thread-safe. This means that this routine may be safely used by multiple threads without the need for any user-provided thread locks. However, the routine is not interrupt safe. Typically, this is due to the use of memory allocation routines such as <i>malloc</i> or other non-MPICH runtime routines that are themselves not interrupt-safe.</p>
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
<dt><b>MPI_ERR_WIN</b></dt> 
<dd>- Invalid MPI window object</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl>
