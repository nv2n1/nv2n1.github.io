---
title: "MPI_Info_create_env(3)"
name: "mpi_info_create_env"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_info_create_env/"
description: "MPI_Info_create_env – Creates an info object containing information about the application"
---

<p>MPI_Info_create_env – Creates an info object containing information about the application</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Info_create_env(int argc, char *argv[], MPI_Info *info)</code></pre><h2>INPUT/OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>argc</b></dt> 
<dd>- argc (None)</dd> 
<dt><b>argv</b></dt> 
<dd>- argv (None)  </dd>
</dl> <h2>OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>info</b></dt> 
<dd>- info object (handle)  </dd>
</dl> <h2>NOTES FOR C</h2>
<p><i>MPI_Info_create_env</i> accepts NULL as input parameters. Doing so impacts the returned value.</p>
 <h2>NOTES FOR FORTRAN</h2>
<p>The Fortran binding for <i>MPI_Info_create_env</i> does not take argc and argv. . vb subroutine MPI_INFO_CREATE_ENV(info, ierr) integer info, ierr . ve</p>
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
