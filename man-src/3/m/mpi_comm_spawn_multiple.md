---
title: "MPI_Comm_spawn_multiple(3)"
name: "mpi_comm_spawn_multiple"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_comm_spawn_multiple/"
description: "MPI_Comm_spawn_multiple – Spawn up multiple MPI applications"
---

<p>MPI_Comm_spawn_multiple – Spawn up multiple MPI applications</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Comm_spawn_multiple(int count, char *array_of_commands[],
char **array_of_argv[],
const int array_of_maxprocs[],
const MPI_Info array_of_info[], int root,
MPI_Comm comm, MPI_Comm *intercomm,
int array_of_errcodes[])</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>count</b></dt> 
<dd>- number of commands (positive integer)</dd> 
<dt><b>array_of_commands</b></dt> 
<dd>- programs to be executed (array of strings)</dd> 
<dt><b>array_of_argv</b></dt> 
<dd>- arguments for commands (array of array of strings)</dd> 
<dt><b>array_of_maxprocs</b></dt> 
<dd>- maximum number of processes to start for each command (integer)</dd> 
<dt><b>array_of_info</b></dt> 
<dd>- info objects telling the runtime system where and how to start processes (handle)</dd> 
<dt><b>root</b></dt> 
<dd>- rank of process in which previous arguments are examined (integer)</dd> 
<dt><b>comm</b></dt> 
<dd>- intra-communicator containing group of spawning processes (handle)  </dd>
</dl> <h2>OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>intercomm</b></dt> 
<dd>- inter-communicator between original group and the newly spawned group (handle)</dd> 
<dt><b>array_of_errcodes</b></dt> 
<dd>- one error code per process (integer)  </dd>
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
<dt><b>MPI_ERR_COMM</b></dt> 
<dd>- Invalid communicator. A common error is to use a null communicator in a call (not even allowed in <i>MPI_Comm_rank</i> ).</dd> 
<dt><b>MPI_ERR_COUNT</b></dt> 
<dd>- Invalid count argument. Count arguments must be non-negative; a count of zero is often valid.</dd> 
<dt><b>MPI_ERR_INFO</b></dt> 
<dd>- Invalid Info</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl>
