---
title: "MPI_Comm_create_keyval(3)"
name: "mpi_comm_create_keyval"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_comm_create_keyval/"
description: "MPI_Comm_create_keyval – Create a new attribute key"
---

<p>MPI_Comm_create_keyval – Create a new attribute key</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Comm_create_keyval(MPI_Comm_copy_attr_function *comm_copy_attr_fn,
MPI_Comm_delete_attr_function *comm_delete_attr_fn,
int *comm_keyval, void *extra_state)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>comm_copy_attr_fn</b></dt> 
<dd>- copy callback function for comm_keyval (function)</dd> 
<dt><b>comm_delete_attr_fn</b></dt> 
<dd>- delete callback function for comm_keyval (function)</dd> 
<dt><b>extra_state</b></dt> 
<dd>- extra state for callback function (None)  </dd>
</dl> <h2>OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>comm_keyval</b></dt> 
<dd>- key value for future access (integer)  </dd>
</dl> <h2>NOTES</h2>
<p>Key values are global (available for any and all communicators).</p>
<p>Default copy and delete functions are available. These are</p>
<dl> 
<dt><b>MPI_COMM_NULL_COPY_FN</b></dt> 
<dd>- empty copy function</dd> 
<dt><b>MPI_COMM_NULL_DELETE_FN</b></dt> 
<dd>- empty delete function</dd> 
<dt><b>MPI_COMM_DUP_FN</b></dt> 
<dd>- simple dup function <p>There are subtle differences between C and Fortran that require that the copy_fn be written in the same language from which <i>MPI_Comm_create_keyval</i> is called. This should not be a problem for most users; only programmers using both Fortran and C in the same program need to be sure that they follow this rule.</p>   </dd>
</dl> <h2>RETURN VALUE FROM ATTRIBUTE CALLBACKS</h2>
<p>The MPI-2 versions of the attribute callbacks should return either <i>MPI_SUCCESS</i> on success or a valid MPI error code or class on failure. The MPI standard is ambiguous on this point, but as MPI-2 provides the routines <i>MPI_Add_error_class</i> and <i>MPI_Add_error_code</i> that allow the user to define and use MPI error codes and classes.</p>
 <h2>THREAD AND INTERRUPT SAFETY</h2>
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
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>MPI_Comm_free_keyval</p>
