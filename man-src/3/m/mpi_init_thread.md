---
title: "MPI_Init_thread(3)"
name: "mpi_init_thread"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_init_thread/"
description: "MPI_Init_thread – Initialize the MPI execution environment"
---

<p>MPI_Init_thread – Initialize the MPI execution environment</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Init_thread(int *argc, char ***argv, int required, int *provided)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>required</b></dt> 
<dd>- desired level of thread support (integer)  </dd>
</dl> <h2>INPUT/OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>argc</b></dt> 
<dd>- argc (None)</dd> 
<dt><b>argv</b></dt> 
<dd>- argv (None)  </dd>
</dl> <h2>OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>provided</b></dt> 
<dd>- provided level of thread support (integer)  </dd>
</dl> <h2>COMMAND LINE ARGUMENTS</h2>
<p>MPI specifies no command-line arguments but does allow an MPI implementation to make use of them. See <i>MPI_INIT</i> for a description of the command line arguments supported by <i>MPI_INIT</i> and <i>MPI_INIT_THREAD</i> .</p>

 <h2>NOTES</h2>
<p>The valid values for the level of thread support are:</p>
<dl> 
<dt><b>MPI_THREAD_SINGLE</b></dt> 
<dd>- Only one thread will execute.</dd> 
<dt><b>MPI_THREAD_FUNNELED</b></dt> 
<dd>- The process may be multi-threaded, but only the main thread will make MPI calls (all MPI calls are funneled to the main thread).</dd> 
<dt><b>MPI_THREAD_SERIALIZED</b></dt> 
<dd>- The process may be multi-threaded, and multiple threads may make MPI calls, but only one at a time: MPI calls are not made concurrently from two distinct threads (all MPI calls are serialized).</dd> 
<dt><b>MPI_THREAD_MULTIPLE</b></dt> 
<dd>- Multiple threads may call MPI, with no restrictions.  </dd>
</dl> <h2>NOTES FOR FORTRAN</h2>
<p>Note that the Fortran binding for this routine does not have the <i>argc</i> and <i>argv</i> arguments. ( <i>MPI_INIT_THREAD(required, provided, ierror)</i> )</p>
 <h2>ERRORS</h2>
<p>All MPI routines (except <i>MPI_Wtime</i> and <i>MPI_Wtick</i> ) return an error value; C routines as the value of the function and Fortran routines in the last argument. Before the value is returned, the current MPI error handler is called. By default, this error handler aborts the MPI job. The error handler may be changed with <i>MPI_Comm_set_errhandler</i> (for communicators), <i>MPI_File_set_errhandler</i> (for files), and <i>MPI_Win_set_errhandler</i> (for RMA windows). The MPI-1 routine <i>MPI_Errhandler_set</i> may be used but its use is deprecated. The predefined error handler <i>MPI_ERRORS_RETURN</i> may be used to cause error values to be returned. Note that MPI does <b>not</b> guarantee that an MPI program can continue past an error; however, MPI implementations will attempt to continue whenever possible.</p>

<dl> 
<dt><b>MPI_SUCCESS</b></dt> 
<dd>- No error; MPI routine completed successfully.</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>MPI_Init, MPI_Finalize</p>
