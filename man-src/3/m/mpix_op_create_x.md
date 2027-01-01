---
title: "MPIX_Op_create_x(3)"
name: "mpix_op_create_x"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpix_op_create_x/"
description: "MPIX_Op_create_x – Creates a user-defined reduction op with an extra_state"
---

<p>MPIX_Op_create_x – Creates a user-defined reduction op with an extra_state</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPIX_Op_create_x(MPIX_User_function_x *user_fn_x,
MPIX_Destructor_function *destructor_fn, int commute,
void *extra_state, MPI_Op *op)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>user_fn_x</b></dt> 
<dd>- user defined function with extra_state (function)</dd> 
<dt><b>destructor_fn</b></dt> 
<dd>- callback when op is freed (function)</dd> 
<dt><b>commute</b></dt> 
<dd>- true if commutative; false otherwise. (logical)</dd> 
<dt><b>extra_state</b></dt> 
<dd>- extra state (None)  </dd>
</dl> <h2>OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>op</b></dt> 
<dd>- operation (handle)  </dd>
</dl> <h2>NOTES ON MPIX_USER_FUNCTION_X</h2>
<p>The calling list for the user function type is</p>
<pre>typedef void (MPIX_User_function_x) (void * a, void * b,
MPI_Count len, MPI_Datatype datatype,
void *extra_state);</pre>
<p>There are a few differences from MPI_User_function used in MPI_Op_create. 1. It passes len and datatype as scalar input, rather than as addresses. 2. The len is of MPI_Count, rather than int. 3. It accepts a void *extra_state which is passed from users during MPIX_Op_create_x.</p>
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
</dl>
