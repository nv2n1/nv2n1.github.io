---
title: "MPI_T_finalize(3)"
name: "mpi_t_finalize"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_t_finalize/"
description: "MPI_T_finalize – Finalize the MPI tool information interface"
---

<p>MPI_T_finalize – Finalize the MPI tool information interface</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_T_finalize(void)</code></pre><h2>NOTES</h2>
<p>This routine may be called as often as the corresponding MPI_T_init_thread() routine up to the current point of execution. Calling it more times returns a corresponding error code. As long as the number of calls to MPI_T_finalize() is smaller than the number of calls to MPI_T_init_thread() up to the current point of execution, the MPI tool information interface remains initialized and calls to its routines are permissible. Further, additional calls to MPI_T_init_thread() after one or more calls to MPI_T_finalize() are permissible. Once MPI_T_finalize() is called the same number of times as the routine MPI_T_init_thread() up to the current point of execution, the MPI tool information interface is no longer initialized. The interface can be reinitialized by subsequent calls to MPI_T_init_thread().</p>
<p>At the end of the program execution, unless MPI_Abort() is called, an application must have called MPI_T_init_thread() and MPI_T_finalize() an equal number of times.</p>
 <h2>THREAD AND INTERRUPT SAFETY</h2>
<p>This routine is thread-safe. This means that this routine may be safely used by multiple threads without the need for any user-provided thread locks. However, the routine is not interrupt safe. Typically, this is due to the use of memory allocation routines such as <i>malloc</i> or other non-MPICH runtime routines that are themselves not interrupt-safe.</p>
 <h2>ERRORS</h2>
<p>All MPI routines (except <i>MPI_Wtime</i> and <i>MPI_Wtick</i> ) return an error value; C routines as the value of the function and Fortran routines in the last argument. Before the value is returned, the current MPI error handler is called. By default, this error handler aborts the MPI job. The error handler may be changed with <i>MPI_Comm_set_errhandler</i> (for communicators), <i>MPI_File_set_errhandler</i> (for files), and <i>MPI_Win_set_errhandler</i> (for RMA windows). The MPI-1 routine <i>MPI_Errhandler_set</i> may be used but its use is deprecated. The predefined error handler <i>MPI_ERRORS_RETURN</i> may be used to cause error values to be returned. Note that MPI does <b>not</b> guarantee that an MPI program can continue past an error; however, MPI implementations will attempt to continue whenever possible.</p>

<dl> 
<dt><b>MPI_SUCCESS</b></dt> 
<dd>- No error; MPI routine completed successfully.</dd> 
<dt><b>MPI_T_ERR_NOT_INITIALIZED</b></dt> 
<dd>- The MPI tool information interface is not initialized.</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>MPI_T_init_thread</p>
