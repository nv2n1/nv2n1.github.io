---
title: "MPI_T_event_register_callback(3)"
name: "mpi_t_event_register_callback"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_t_event_register_callback/"
description: "MPI_T_event_register_callback – Associates a user-defined function with an allocated event-registration handle"
---

<p>MPI_T_event_register_callback – Associates a user-defined function with an allocated event-registration handle</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_T_event_register_callback(MPI_T_event_registration event_registration,
MPI_T_cb_safety cb_safety, MPI_Info info,
void *user_data,
MPI_T_event_cb_function event_cb_function)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>event_registration</b></dt> 
<dd>- event registration (handle)</dd> 
<dt><b>cb_safety</b></dt> 
<dd>- maximum callback safety level (integer)</dd> 
<dt><b>info</b></dt> 
<dd>- info object (handle)</dd> 
<dt><b>user_data</b></dt> 
<dd>- pointer to a user-controlled buffer (None)</dd> 
<dt><b>event_cb_function</b></dt> 
<dd>- pointer to user-defined callback function (function)  </dd>
</dl> <h2>THREAD AND INTERRUPT SAFETY</h2>
<p>This routine is thread-safe. This means that this routine may be safely used by multiple threads without the need for any user-provided thread locks. However, the routine is not interrupt safe. Typically, this is due to the use of memory allocation routines such as <i>malloc</i> or other non-MPICH runtime routines that are themselves not interrupt-safe.</p>
 <h2>ERRORS</h2>
<p>All MPI routines (except <i>MPI_Wtime</i> and <i>MPI_Wtick</i> ) return an error value; C routines as the value of the function and Fortran routines in the last argument. Before the value is returned, the current MPI error handler is called. By default, this error handler aborts the MPI job. The error handler may be changed with <i>MPI_Comm_set_errhandler</i> (for communicators), <i>MPI_File_set_errhandler</i> (for files), and <i>MPI_Win_set_errhandler</i> (for RMA windows). The MPI-1 routine <i>MPI_Errhandler_set</i> may be used but its use is deprecated. The predefined error handler <i>MPI_ERRORS_RETURN</i> may be used to cause error values to be returned. Note that MPI does <b>not</b> guarantee that an MPI program can continue past an error; however, MPI implementations will attempt to continue whenever possible.</p>

<dl> 
<dt><b>MPI_SUCCESS</b></dt> 
<dd>- No error; MPI routine completed successfully.</dd> 
<dt><b>MPI_ERR_INFO</b></dt> 
<dd>- Invalid Info</dd> 
<dt><b>MPI_T_ERR_INVALID_HANDLE</b></dt> 
<dd>- The handle is invalid.</dd> 
<dt><b>MPI_T_ERR_NOT_INITIALIZED</b></dt> 
<dd>- The MPI tool information interface is not initialized.</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl>
