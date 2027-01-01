---
title: "MPI_Init(3)"
name: "mpi_init"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_init/"
description: "MPI_Init – Initialize the MPI execution environment"
---

<p>MPI_Init – Initialize the MPI execution environment</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Init(int *argc, char ***argv)</code></pre><h2>INPUT/OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>argc</b></dt> 
<dd>- argc (None)</dd> 
<dt><b>argv</b></dt> 
<dd>- argv (None)  </dd>
</dl> <h2>NOTES</h2>
<p>The MPI standard does not say what a program can do before an <i>MPI_INIT</i> or after an <i>MPI_FINALIZE</i> . In the MPICH implementation, you should do as little as possible. In particular, avoid anything that changes the external state of the program, such as opening files, reading standard input or writing to standard output.</p>
 <h2>THREAD LEVEL</h2>
<p>MPICH by default set thread level to MPI_THREAD_SINGLE. This can be changed by setting MPIR_CVAR_DEFAULT_THREAD_LEVEL.</p>
 <h2>THREAD AND SIGNAL SAFETY</h2>
<p>This routine must be called by one thread only. That thread is called the <b>main thread</b> and must be the thread that calls <i>MPI_Finalize</i> .</p>

 <h2>NOTES FOR C</h2>
<p>As of MPI-2, <i>MPI_Init</i> will accept NULL as input parameters. Doing so will impact the values stored in <i>MPI_INFO_ENV</i> .</p>

 <h2>NOTES FOR FORTRAN</h2>
<p>The Fortran binding for <i>MPI_Init</i> has only the error return</p>
<pre>subroutine MPI_INIT(ierr)
integer ierr</pre>

 <h2>ERRORS</h2>
<p>All MPI routines (except <i>MPI_Wtime</i> and <i>MPI_Wtick</i> ) return an error value; C routines as the value of the function and Fortran routines in the last argument. Before the value is returned, the current MPI error handler is called. By default, this error handler aborts the MPI job. The error handler may be changed with <i>MPI_Comm_set_errhandler</i> (for communicators), <i>MPI_File_set_errhandler</i> (for files), and <i>MPI_Win_set_errhandler</i> (for RMA windows). The MPI-1 routine <i>MPI_Errhandler_set</i> may be used but its use is deprecated. The predefined error handler <i>MPI_ERRORS_RETURN</i> may be used to cause error values to be returned. Note that MPI does <b>not</b> guarantee that an MPI program can continue past an error; however, MPI implementations will attempt to continue whenever possible.</p>

<dl> 
<dt><b>MPI_SUCCESS</b></dt> 
<dd>- No error; MPI routine completed successfully.</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>MPI_Init_thread, MPI_Finalize</p>
