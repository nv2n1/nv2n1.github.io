---
title: "MPI_Win_create_c(3)"
name: "mpi_win_create_c"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_win_create_c/"
description: "MPI_Win_create – Create an MPI Window object for one-sided communication"
---

<p>MPI_Win_create – Create an MPI Window object for one-sided communication</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Win_create(void *base, MPI_Aint size, int disp_unit, MPI_Info info,
MPI_Comm comm, MPI_Win *win)
int MPI_Win_create_c(void *base, MPI_Aint size, MPI_Aint disp_unit,
MPI_Info info, MPI_Comm comm, MPI_Win *win)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>base</b></dt> 
<dd>- initial address of window (choice)</dd> 
<dt><b>size</b></dt> 
<dd>- size of window in bytes (non-negative integer)</dd> 
<dt><b>disp_unit</b></dt> 
<dd>- local unit size for displacements, in bytes (positive integer)</dd> 
<dt><b>info</b></dt> 
<dd>- info argument (handle)</dd> 
<dt><b>comm</b></dt> 
<dd>- intra-communicator (handle)  </dd>
</dl> <h2>OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>win</b></dt> 
<dd>- window object (handle)  </dd>
</dl> <h2>NOTES</h2>
<p>The displacement unit argument is provided to facilitate address arithmetic in RMA operations: the target displacement argument of an RMA operation is scaled by the factor disp_unit specified by the target process, at window creation.</p>
<p>The info argument provides optimization hints to the runtime about the expected usage pattern of the window. The following info keys are predefined.</p>

<dl> 
<dt><b>no_locks</b></dt> 
<dd>- If set to true, then the implementation may assume that passive target synchronization (i.e., <i>MPI_Win_lock</i> , <i>MPI_Win_lock_all</i> ) will not be used on the given window. This implies that this window is not used for 3-party communication, and RMA can be implemented with no (less) asynchronous agent activity at this process.  </dd> 
<dt><b>accumulate_ordering</b></dt> 
<dd>- Controls the ordering of accumulate operations at the target. The argument string should contain a comma-separated list of the following read/write ordering rules, where e.g. &quot;raw&quot; means read-after-write: &quot;rar,raw,war,waw&quot;.  </dd> 
<dt><b>accumulate_ops</b></dt> 
<dd>- If set to same_op, the implementation will assume that all concurrent accumulate calls to the same target address will use the same operation. If set to same_op_no_op, then the implementation will assume that all concurrent accumulate calls to the same target address will use the same operation or <i>MPI_NO_OP</i> . This can eliminate the need to protect access for certain operation types where the hardware can guarantee atomicity. The default is same_op_no_op.  </dd> 
<dt><b>mpi_accumulate_granularity</b></dt> 
<dd>- Controls the desired synchronization granularity for accumulate ops. It sets the size of memory range in bytes for which the MPI library should acquire a synchronization primitive to ensure the atomicity of updates. The default is 0 which let the MPI library decides the granularity. When the info hint is set to a positive value, the actual range of synchroniation is round-up to the next size that fits the Datatype used in the accumulate operation (see MPI standard 4.1). All processes in the group of a windows must set to the same value.  </dd>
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
<dt><b>MPI_ERR_COMM</b></dt> 
<dd>- Invalid communicator. A common error is to use a null communicator in a call (not even allowed in <i>MPI_Comm_rank</i> ).</dd> 
<dt><b>MPI_ERR_DISP</b></dt> 
<dd>-</dd> 
<dt><b>MPI_ERR_INFO</b></dt> 
<dd>- Invalid Info</dd> 
<dt><b>MPI_ERR_SIZE</b></dt> 
<dd>-</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>MPI_Win_allocate MPI_Win_allocate_shared MPI_Win_create_dynamic MPI_Win_free</p>
