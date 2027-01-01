---
title: "MPI_T_cvar_write(3)"
name: "mpi_t_cvar_write"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_t_cvar_write/"
description: "MPI_T_cvar_write – Write a control variable"
---

<p>MPI_T_cvar_write – Write a control variable</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_T_cvar_write(MPI_T_cvar_handle handle, const void *buf)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>handle</b></dt> 
<dd>- handle to the control variable to be written (handle)</dd> 
<dt><b>buf</b></dt> 
<dd>- initial address of storage location for variable value (choice)  </dd>
</dl> <h2>THREAD AND INTERRUPT SAFETY</h2>
<p>This routine is thread-safe. This means that this routine may be safely used by multiple threads without the need for any user-provided thread locks. However, the routine is not interrupt safe. Typically, this is due to the use of memory allocation routines such as <i>malloc</i> or other non-MPICH runtime routines that are themselves not interrupt-safe.</p>
 <h2>ERRORS</h2>
<p>All MPI routines (except <i>MPI_Wtime</i> and <i>MPI_Wtick</i> ) return an error value; C routines as the value of the function and Fortran routines in the last argument. Before the value is returned, the current MPI error handler is called. By default, this error handler aborts the MPI job. The error handler may be changed with <i>MPI_Comm_set_errhandler</i> (for communicators), <i>MPI_File_set_errhandler</i> (for files), and <i>MPI_Win_set_errhandler</i> (for RMA windows). The MPI-1 routine <i>MPI_Errhandler_set</i> may be used but its use is deprecated. The predefined error handler <i>MPI_ERRORS_RETURN</i> may be used to cause error values to be returned. Note that MPI does <b>not</b> guarantee that an MPI program can continue past an error; however, MPI implementations will attempt to continue whenever possible.</p>

<dl> 
<dt><b>MPI_SUCCESS</b></dt> 
<dd>- No error; MPI routine completed successfully.</dd> 
<dt><b>MPI_T_ERR_CVAR_SET_NEVER</b></dt> 
<dd>- The control variable can not be set until end of execution.</dd> 
<dt><b>MPI_T_ERR_CVAR_SET_NOT_NOW</b></dt> 
<dd>- The control variable can not be set at this moment.</dd> 
<dt><b>MPI_T_ERR_INVALID</b></dt> 
<dd>- Invalid use of the interface or bad parameter values(s).</dd> 
<dt><b>MPI_T_ERR_INVALID_HANDLE</b></dt> 
<dd>- The handle is invalid.</dd> 
<dt><b>MPI_T_ERR_NOT_INITIALIZED</b></dt> 
<dd>- The MPI tool information interface is not initialized.</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl>
