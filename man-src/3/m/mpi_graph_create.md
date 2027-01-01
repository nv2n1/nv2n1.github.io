---
title: "MPI_Graph_create(3)"
name: "mpi_graph_create"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_graph_create/"
description: "MPI_Graph_create – Makes a new communicator to which topology information"
---

<p>MPI_Graph_create – Makes a new communicator to which topology information</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Graph_create(MPI_Comm comm_old, int nnodes, const int indx[],
const int edges[], int reorder, MPI_Comm *comm_graph)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>comm_old</b></dt> 
<dd>- input communicator (handle)</dd> 
<dt><b>nnodes</b></dt> 
<dd>- number of nodes in graph (integer)</dd> 
<dt><b>indx</b></dt> 
<dd>- array of integers describing node degrees (see below)</dd> 
<dt><b>edges</b></dt> 
<dd>- array of integers describing graph edges (see below)</dd> 
<dt><b>reorder</b></dt> 
<dd>- ranking may be reordered (true) or not (false)  </dd>
</dl> <h2>OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>comm_graph</b></dt> 
<dd>- communicator with graph topology added (handle)  </dd>
</dl> <h2>NOTES</h2>
<p>Each process must provide a description of the entire graph, not just the neighbors of the calling process.</p>
 <h2>ALGORITHM</h2>
<p>We ignore the <i>reorder</i> info currently.</p>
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
<dt><b>MPI_ERR_COMM</b></dt> 
<dd>- Invalid communicator. A common error is to use a null communicator in a call (not even allowed in <i>MPI_Comm_rank</i> ).</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl>
