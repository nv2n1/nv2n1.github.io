---
title: "MPI_T_pvar_write(3)"
name: "mpi_t_pvar_write"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_t_pvar_write/"
description: "MPI_T_pvar_write – Write a performance variable"
---

<p>MPI_T_pvar_write – Write a performance variable</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_T_pvar_write(MPI_T_pvar_session session, MPI_T_pvar_handle handle,
const void *buf)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>session</b></dt> 
<dd>- identifier of performance experiment session (handle)</dd> 
<dt><b>handle</b></dt> 
<dd>- handle of a performance variable (handle)</dd> 
<dt><b>buf</b></dt> 
<dd>- initial address of storage location for variable value (choice)  </dd>
</dl> <h2>NOTES</h2>
<p>The MPI_T_pvar_write() call attempts to write the value of the performance variable with the handle identified by the parameter handle in the session identified by the parameter session. The value to be written is passed in the buffer identified by the parameter buf. The user must ensure that the buffer is of the appropriate size to hold the entire value of the performance variable (based on the datatype and count returned by the corresponding previous calls to MPI_T_pvar_get_info() and MPI_T_pvar_handle_alloc(), respectively).</p>
<p>The constant MPI_T_PVAR_ALL_HANDLES cannot be used as an argument for the function MPI_T_pvar_write().</p>
 <h2>THREAD AND INTERRUPT SAFETY</h2>
<p>This routine is thread-safe. This means that this routine may be safely used by multiple threads without the need for any user-provided thread locks. However, the routine is not interrupt safe. Typically, this is due to the use of memory allocation routines such as <i>malloc</i> or other non-MPICH runtime routines that are themselves not interrupt-safe.</p>
 <h2>ERRORS</h2>
<p>All MPI routines (except <i>MPI_Wtime</i> and <i>MPI_Wtick</i> ) return an error value; C routines as the value of the function and Fortran routines in the last argument. Before the value is returned, the current MPI error handler is called. By default, this error handler aborts the MPI job. The error handler may be changed with <i>MPI_Comm_set_errhandler</i> (for communicators), <i>MPI_File_set_errhandler</i> (for files), and <i>MPI_Win_set_errhandler</i> (for RMA windows). The MPI-1 routine <i>MPI_Errhandler_set</i> may be used but its use is deprecated. The predefined error handler <i>MPI_ERRORS_RETURN</i> may be used to cause error values to be returned. Note that MPI does <b>not</b> guarantee that an MPI program can continue past an error; however, MPI implementations will attempt to continue whenever possible.</p>

<dl> 
<dt><b>MPI_SUCCESS</b></dt> 
<dd>- No error; MPI routine completed successfully.</dd> 
<dt><b>MPI_T_ERR_INVALID</b></dt> 
<dd>- Invalid use of the interface or bad parameter values(s).</dd> 
<dt><b>MPI_T_ERR_INVALID_HANDLE</b></dt> 
<dd>- The handle is invalid.</dd> 
<dt><b>MPI_T_ERR_INVALID_SESSION</b></dt> 
<dd>- Session argument is not valid.</dd> 
<dt><b>MPI_T_ERR_NOT_INITIALIZED</b></dt> 
<dd>- The MPI tool information interface is not initialized.</dd> 
<dt><b>MPI_T_ERR_PVAR_NO_WRITE</b></dt> 
<dd>- The performance variable can not be written or reset.</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl>
