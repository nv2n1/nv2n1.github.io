---
title: "MPI_Comm_get_parent(3)"
name: "mpi_comm_get_parent"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_comm_get_parent/"
description: "MPI_Comm_get_parent – Return the parent communicator for this process"
---

<p>MPI_Comm_get_parent – Return the parent communicator for this process</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Comm_get_parent(MPI_Comm *parent)</code></pre><h2>OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>parent</b></dt> 
<dd>- the parent communicator (handle)  </dd>
</dl> <h2>NOTES</h2>
<p>If a process was started with <i>MPI_Comm_spawn</i> or <i>MPI_Comm_spawn_multiple</i> , <i>MPI_Comm_get_parent</i> returns the parent intercommunicator of the current process. This parent intercommunicator is created implicitly inside of <i>MPI_Init</i> and is the same intercommunicator returned by <i>MPI_Comm_spawn</i> in the parents.</p>
<p>If the process was not spawned, <i>MPI_Comm_get_parent</i> returns <i>MPI_COMM_NULL</i> .</p>

<p>After the parent communicator is freed or disconnected, <i>MPI_Comm_get_parent</i> returns <i>MPI_COMM_NULL</i> .</p>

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
