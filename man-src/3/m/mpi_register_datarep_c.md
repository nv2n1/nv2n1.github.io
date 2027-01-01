---
title: "MPI_Register_datarep_c(3)"
name: "mpi_register_datarep_c"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_register_datarep_c/"
description: "MPI_Register_datarep – Register a set of user-provided data conversion"
---

<p>MPI_Register_datarep – Register a set of user-provided data conversion</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Register_datarep(const char *datarep,
MPI_Datarep_conversion_function *read_conversion_fn,
MPI_Datarep_conversion_function *write_conversion_fn,
MPI_Datarep_extent_function *dtype_file_extent_fn,
void *extra_state)
int MPI_Register_datarep_c(const char *datarep,
MPI_Datarep_conversion_function_c *read_conversion_fn,
MPI_Datarep_conversion_function_c *write_conversion_fn,
MPI_Datarep_extent_function *dtype_file_extent_fn,
void *extra_state)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>datarep</b></dt> 
<dd>- data representation identifier (string)</dd> 
<dt><b>read_conversion_fn</b></dt> 
<dd>- function invoked to convert from file representation to native representation (function)</dd> 
<dt><b>write_conversion_fn</b></dt> 
<dd>- function invoked to convert from native representation to file representation (function)</dd> 
<dt><b>dtype_file_extent_fn</b></dt> 
<dd>- function invoked to get the extent of a datatype as represented in the file (function)</dd> 
<dt><b>extra_state</b></dt> 
<dd>- extra state (None)  </dd>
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
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl>
