---
title: "MPI_Win_lock_all(3)"
name: "mpi_win_lock_all"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_win_lock_all/"
description: "MPI_Win_lock_all – Begin an RMA access epoch at all processes on the given window"
---

<p>MPI_Win_lock_all – Begin an RMA access epoch at all processes on the given window</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Win_lock_all(int assert, MPI_Win win)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>assert</b></dt> 
<dd>- program assertion (integer)</dd> 
<dt><b>win</b></dt> 
<dd>- window object (handle)  </dd>
</dl> <h2>NOTES</h2>
<p>This call is not collective.</p>
<p>The <i>assert</i> argument is used to indicate special conditions for the fence that an implementation may use to optimize the <i>MPI_Win_lock_all</i> operation. The value zero is always correct. Other assertion values may be or'ed together. Assertions that are valid for <i>MPI_Win_lock_all</i> are:</p>

<dl> 
<dt><b><i>MPI_MODE_NOCHECK</i></b></dt> 
<dd> <p>- No other process holds, or will attempt to acquire a conflicting lock, while the caller holds the window lock. This is useful when mutual exclusion is achieved by other means, but the coherence operations that may be attached to the lock and unlock calls are still required.</p> <p>There may be additional overheads associated with using <i>MPI_Win_lock</i> and <i>MPI_Win_lock_all</i> concurrently on the same window. These overheads could be avoided by specifying the assertion <i>MPI_MODE_NOCHECK</i> when possible</p>  </dd>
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
<dt><b>MPI_ERR_WIN</b></dt> 
<dd>- Invalid MPI window object</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>MPI_Win_unlock_all</p>
