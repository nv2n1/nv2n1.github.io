---
title: "MPI_Win_shared_query_c(3)"
name: "mpi_win_shared_query_c"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_win_shared_query_c/"
description: "MPI_Win_shared_query – Query the size and base pointer for a patch of a shared memory window"
---

<p>MPI_Win_shared_query – Query the size and base pointer for a patch of a shared memory window</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Win_shared_query(MPI_Win win, int rank, MPI_Aint *size, int *disp_unit,
void *baseptr)
int MPI_Win_shared_query_c(MPI_Win win, int rank, MPI_Aint *size,
MPI_Aint *disp_unit, void *baseptr)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>win</b></dt> 
<dd>- shared memory window object (handle)</dd> 
<dt><b>rank</b></dt> 
<dd>- rank in the group of window win or MPI_PROC_NULL (non-negative integer)  </dd>
</dl> <h2>OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>size</b></dt> 
<dd>- size of the window segment (non-negative integer)</dd> 
<dt><b>disp_unit</b></dt> 
<dd>- local unit size for displacements, in bytes (positive integer)</dd> 
<dt><b>baseptr</b></dt> 
<dd>- address for load/store access to window segment (choice)  </dd>
</dl> <h2>NOTES</h2>
<p>The returned baseptr points to the calling process <i>address space of the</i> shared segment belonging to the target rank.</p>
 <h2>THREAD AND INTERRUPT SAFETY</h2>
<p>This routine is thread-safe. This means that this routine may be safely used by multiple threads without the need for any user-provided thread locks. However, the routine is not interrupt safe. Typically, this is due to the use of memory allocation routines such as malloc <i>or other non-MPICH runtime routines that are themselves not interrupt-safe.</i></p>
 <h2>NOTES FOR FORTRAN</h2>
<p>All MPI routines in Fortran (except for MPI_WTIME <i>and</i> MPI_WTICK <i>) have</i> an additional argument ierr <i>at the end of the argument list.</i> ierr <i>is an integer and has the same meaning as the return value of the routine</i> in C. In Fortran, MPI routines are subroutines, and are invoked with the call <i>statement.</i></p>
<p>All MPI objects (e.g., MPI_Datatype <i>,</i> MPI_Comm <i>) are of type</i> INTEGER <i>in Fortran.</i></p>
 <h2>ERRORS</h2>
<p>All MPI routines (except MPI_Wtime <i>and</i> MPI_Wtick <i>) return an error value;</i> C routines as the value of the function and Fortran routines in the last argument. Before the value is returned, the current MPI error handler is called. By default, this error handler aborts the MPI job. The error handler may be changed with MPI_Comm_set_errhandler <i>(for communicators),</i> MPI_File_set_errhandler <i>(for files), and</i> MPI_Win_set_errhandler <i>(for</i> RMA windows). The MPI-1 routine MPI_Errhandler_set <i>may be used but</i> its use is deprecated. The predefined error handler MPI_ERRORS_RETURN <i>may be used to cause error values to be returned.</i> Note that MPI does <b>not</b> guarantee that an MPI program can continue past an error; however, MPI implementations will attempt to continue whenever possible.</p>

<dl> 
<dt><b>MPI_SUCCESS</b></dt> 
<dd>- No error; MPI routine completed successfully.</dd> 
<dt><b>MPI_ERR_ARG</b></dt> 
<dd>- Invalid argument. Some argument is invalid and is not identified by a specific error class (e.g., MPI_ERR_RANK <i>).</i></dd> 
<dt><b>MPI_ERR_RANK</b></dt> 
<dd>- Invalid source or destination rank. Ranks must be between zero and the size of the communicator minus one; ranks in a receive ( MPI_Recv <i>,</i> MPI_Irecv <i>,</i> MPI_Sendrecv <i>, etc.) may also be</i> MPI_ANY_SOURCE <i>.</i></dd> 
<dt><b>MPI_ERR_WIN</b></dt> 
<dd>- Invalid MPI window object</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use MPI_Error_string <i>to get more information</i> about this error code.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>MPI_Win_allocate_shared</p>
