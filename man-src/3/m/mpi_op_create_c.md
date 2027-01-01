---
title: "MPI_Op_create_c(3)"
name: "mpi_op_create_c"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_op_create_c/"
description: "MPI_Op_create – Creates a user-defined combination function handle"
---

<p>MPI_Op_create – Creates a user-defined combination function handle</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Op_create(MPI_User_function *user_fn, int commute, MPI_Op *op)
int MPI_Op_create_c(MPI_User_function_c *user_fn, int commute, MPI_Op *op)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>user_fn</b></dt> 
<dd>- user defined function (function)</dd> 
<dt><b>commute</b></dt> 
<dd>- true if commutative; false otherwise. (logical)  </dd>
</dl> <h2>OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>op</b></dt> 
<dd>- operation (handle)  </dd>
</dl> <h2>NOTES ON THE USER FUNCTION</h2>
<p>For MPI_Op_create, the calling list for the user function type is</p>
<pre>typedef void (MPI_User_function) (void * a,
void * b, int * len, MPI_Datatype *);</pre>
<p>For MPI_Op_create_c, the calling list for the user function type is</p>
<pre>typedef void (MPI_User_function_c) (void * a,
void * b, MPI_Count * len, MPI_Datatype *);</pre>
<p>where the operation is <i>b[i] = a[i] op b[i]</i> , for <i>i=0,...,len-1</i> . A pointer to the datatype given to the MPI collective computation routine (i.e., <i>MPI_Reduce</i> , <i>MPI_Allreduce</i> , <i>MPI_Scan</i> , or <i>MPI_Reduce_scatter</i> ) is also passed to the user-specified routine.</p>
 <h2>NOTES ON COLLECTIVE OPERATIONS</h2>
<p>The reduction functions ( <i>MPI_Op</i> ) do not return an error value. As a result, if the functions detect an error, all they can do is either call <i>MPI_Abort</i> or silently skip the problem. Thus, if you change the error handler from <i>MPI_ERRORS_ARE_FATAL</i> to something else, for example, <i>MPI_ERRORS_RETURN</i> , then no error may be indicated.</p>
<p>The reason for this is the performance problems in ensuring that all collective routines return the same error value.</p>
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
<p>MPI_Op_free</p>
