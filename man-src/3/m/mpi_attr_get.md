---
title: "MPI_Attr_get(3)"
name: "mpi_attr_get"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_attr_get/"
description: "MPI_Attr_get – Retrieves attribute value by key"
---

<p>MPI_Attr_get – Retrieves attribute value by key</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Attr_get(MPI_Comm comm, int keyval, void *attribute_val, int *flag)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>comm</b></dt> 
<dd>- communicator to which attribute is attached (handle)</dd> 
<dt><b>keyval</b></dt> 
<dd>- key value (integer)  </dd>
</dl> <h2>OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>attribute_val</b></dt> 
<dd>- attribute value, unless flag = false (None)</dd> 
<dt><b>flag</b></dt> 
<dd>- true if an attribute value was extracted; false if no attribute is associated with the key (logical)  </dd>
</dl> <h2>DEPRECATED FUNCTION</h2>
<p>The current MPI standard defines this routine as deprecated. The routine may continue to be used, but new code should use the replacement routine. The replacement for this routine is <i>MPI_Comm_get_attr</i> .</p>

 <h2>THREAD AND INTERRUPT SAFETY</h2>
<p>This routine is thread-safe. This means that this routine may be safely used by multiple threads without the need for any user-provided thread locks. However, the routine is not interrupt safe. Typically, this is due to the use of memory allocation routines such as <i>malloc</i> or other non-MPICH runtime routines that are themselves not interrupt-safe.</p>
 <h2>ERRORS</h2>
<p>All MPI routines (except <i>MPI_Wtime</i> and <i>MPI_Wtick</i> ) return an error value; C routines as the value of the function and Fortran routines in the last argument. Before the value is returned, the current MPI error handler is called. By default, this error handler aborts the MPI job. The error handler may be changed with <i>MPI_Comm_set_errhandler</i> (for communicators), <i>MPI_File_set_errhandler</i> (for files), and <i>MPI_Win_set_errhandler</i> (for RMA windows). The MPI-1 routine <i>MPI_Errhandler_set</i> may be used but its use is deprecated. The predefined error handler <i>MPI_ERRORS_RETURN</i> may be used to cause error values to be returned. Note that MPI does <b>not</b> guarantee that an MPI program can continue past an error; however, MPI implementations will attempt to continue whenever possible.</p>

<dl> 
<dt><b>MPI_SUCCESS</b></dt> 
<dd>- No error; MPI routine completed successfully.</dd> 
<dt><b>MPI_ERR_ARG</b></dt> 
<dd>- Invalid argument. Some argument is invalid and is not identified by a specific error class (e.g., <i>MPI_ERR_RANK</i> ).</dd> 
<dt><b>MPI_ERR_COMM</b></dt> 
<dd>- Invalid communicator. A common error is to use a null communicator in a call (not even allowed in <i>MPI_Comm_rank</i> ).</dd> 
<dt><b>MPI_ERR_KEYVAL</b></dt> 
<dd>- Invalid keyval</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>MPI_Attr_put, MPI_Keyval_create, MPI_Attr_delete, MPI_Comm_get_attr</p>
