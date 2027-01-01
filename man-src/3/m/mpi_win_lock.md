---
title: "MPI_Win_lock(3)"
name: "mpi_win_lock"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_win_lock/"
description: "MPI_Win_lock – Begin an RMA access epoch at the target process"
---

<p>MPI_Win_lock – Begin an RMA access epoch at the target process</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Win_lock(int lock_type, int rank, int assert, MPI_Win win)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>lock_type</b></dt> 
<dd>- either MPI_LOCK_EXCLUSIVE or MPI_LOCK_SHARED (state)</dd> 
<dt><b>rank</b></dt> 
<dd>- rank of locked window (non-negative integer)</dd> 
<dt><b>assert</b></dt> 
<dd>- program assertion (integer)</dd> 
<dt><b>win</b></dt> 
<dd>- window object (handle)  </dd>
</dl> <h2>NOTES</h2>
<p>The name of this routine is misleading. In particular, this routine need not block, except when the target process is the calling process.</p>
<p>Implementations may restrict the use of RMA communication that is synchronized by lock calls to windows in memory allocated by <i>MPI_Alloc_mem</i> . Locks can be used portably only in such memory.</p>
<p>The <i>assert</i> argument is used to indicate special conditions for the fence that an implementation may use to optimize the <i>MPI_Win_lock</i> operation. The value zero is always correct. Other assertion values may be or'ed together. Assertions that are valid for <i>MPI_Win_lock</i> are:</p>

<dl> 
<dt><b>MPI_MODE_NOCHECK</b></dt> 
<dd>- no other process holds, or will attempt to acquire a conflicting lock, while the caller holds the window lock. This is useful when mutual exclusion is achieved by other means, but the coherence operations that may be attached to the lock and unlock calls are still required.  </dd>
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
<dt><b>MPI_ERR_RANK</b></dt> 
<dd>- Invalid source or destination rank. Ranks must be between zero and the size of the communicator minus one; ranks in a receive ( <i>MPI_Recv</i> , <i>MPI_Irecv</i> , <i>MPI_Sendrecv</i> , etc.) may also be <i>MPI_ANY_SOURCE</i> .  </dd> 
<dt><b>MPI_ERR_WIN</b></dt> 
<dd>- Invalid MPI window object</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl>
