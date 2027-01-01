---
title: "MPI_Win_post(3)"
name: "mpi_win_post"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_win_post/"
description: "MPI_Win_post – Start an RMA exposure epoch"
---

<p>MPI_Win_post – Start an RMA exposure epoch</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Win_post(MPI_Group group, int assert, MPI_Win win)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>group</b></dt> 
<dd>- group of origin processes (handle)</dd> 
<dt><b>assert</b></dt> 
<dd>- program assertion (integer)</dd> 
<dt><b>win</b></dt> 
<dd>- window object (handle)  </dd>
</dl> <h2>NOTES</h2>
<p>The <i>assert</i> argument is used to indicate special conditions for the fence that an implementation may use to optimize the <i>MPI_Win_post</i> operation. The value zero is always correct. Other assertion values may be or'ed together. Assertions that are valid for <i>MPI_Win_post</i> are:</p>

<dl> 
<dt><b>MPI_MODE_NOCHECK</b></dt> 
<dd>- the matching calls to <i>MPI_WIN_START</i> have not yet occurred on any origin processes when the call to <i>MPI_WIN_POST</i> is made. The nocheck option can be specified by a post call if and only if it is specified by each matching start call.</dd> 
<dt><b>MPI_MODE_NOSTORE</b></dt> 
<dd>- the local window was not updated by local stores (or local get or receive calls) since last synchronization. This may avoid the need for cache synchronization at the post call.</dd> 
<dt><b>MPI_MODE_NOPUT</b></dt> 
<dd>- the local window will not be updated by put or accumulate calls after the post call, until the ensuing (wait) synchronization. This may avoid the need for cache synchronization at the wait call.  </dd>
</dl> <h2>NOTES FOR FORTRAN</h2>
<p>All MPI routines in Fortran (except for <i>MPI_WTIME</i> and <i>MPI_WTICK</i> ) have an additional argument <i>ierr</i> at the end of the argument list. <i>ierr</i> is an integer and has the same meaning as the return value of the routine in C. In Fortran, MPI routines are subroutines, and are invoked with the <i>call</i> statement.</p>
<p>All MPI objects (e.g., <i>MPI_Datatype</i> , <i>MPI_Comm</i> ) are of type <i>INTEGER</i> in Fortran.</p>
 <h2>ERRORS</h2>
<p>All MPI routines (except <i>MPI_Wtime</i> and <i>MPI_Wtick</i> ) return an error value; C routines as the value of the function and Fortran routines in the last argument. Before the value is returned, the current MPI error handler is called. By default, this error handler aborts the MPI job. The error handler may be changed with <i>MPI_Comm_set_errhandler</i> (for communicators), <i>MPI_File_set_errhandler</i> (for files), and <i>MPI_Win_set_errhandler</i> (for RMA windows). The MPI-1 routine <i>MPI_Errhandler_set</i> may be used but its use is deprecated. The predefined error handler <i>MPI_ERRORS_RETURN</i> may be used to cause error values to be returned. Note that MPI does <b>not</b> guarantee that an MPI program can continue past an error; however, MPI implementations will attempt to continue whenever possible.</p>

<dl> 
<dt><b>MPI_SUCCESS</b></dt> 
<dd>- No error; MPI routine completed successfully.</dd> 
<dt><b>MPI_ERR_GROUP</b></dt> 
<dd>- Null or invalid group passed to function.</dd> 
<dt><b>MPI_ERR_WIN</b></dt> 
<dd>- Invalid MPI window object</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl>
