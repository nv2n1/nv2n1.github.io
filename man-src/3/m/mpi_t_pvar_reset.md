---
title: "MPI_T_pvar_reset(3)"
name: "mpi_t_pvar_reset"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_t_pvar_reset/"
description: "MPI_T_pvar_reset – Reset a performance variable"
---

<p>MPI_T_pvar_reset – Reset a performance variable</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_T_pvar_reset(MPI_T_pvar_session session, MPI_T_pvar_handle handle)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>session</b></dt> 
<dd>- identifier of performance experiment session (handle)</dd> 
<dt><b>handle</b></dt> 
<dd>- handle of a performance variable (handle)  </dd>
</dl> <h2>NOTES</h2>
<p>The MPI_T_pvar_reset() call sets the performance variable with the handle identified by the parameter handle to its starting value. If it is not possible to change the variable, the function returns MPI_T_ERR_PVAR_NO_WRITE. If the constant MPI_T_PVAR_ALL_HANDLES is passed in handle, the MPI implementation attempts to reset all variables within the session identified by the parameter session for which handles have been allocated. In this case, the routine returns MPI_SUCCESS if all variables are reset successfully, otherwise MPI_T_ERR_PVAR_NO_WRITE is returned. Readonly variables are ignored when MPI_T_PVAR_ALL_HANDLES is specified.</p>
 <h2>THREAD AND INTERRUPT SAFETY</h2>
<p>This routine is thread-safe. This means that this routine may be safely used by multiple threads without the need for any user-provided thread locks. However, the routine is not interrupt safe. Typically, this is due to the use of memory allocation routines such as <i>malloc</i> or other non-MPICH runtime routines that are themselves not interrupt-safe.</p>
 <h2>ERRORS</h2>
<p>All MPI routines (except <i>MPI_Wtime</i> and <i>MPI_Wtick</i> ) return an error value; C routines as the value of the function and Fortran routines in the last argument. Before the value is returned, the current MPI error handler is called. By default, this error handler aborts the MPI job. The error handler may be changed with <i>MPI_Comm_set_errhandler</i> (for communicators), <i>MPI_File_set_errhandler</i> (for files), and <i>MPI_Win_set_errhandler</i> (for RMA windows). The MPI-1 routine <i>MPI_Errhandler_set</i> may be used but its use is deprecated. The predefined error handler <i>MPI_ERRORS_RETURN</i> may be used to cause error values to be returned. Note that MPI does <b>not</b> guarantee that an MPI program can continue past an error; however, MPI implementations will attempt to continue whenever possible.</p>

<dl> 
<dt><b>MPI_SUCCESS</b></dt> 
<dd>- No error; MPI routine completed successfully.</dd> 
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
