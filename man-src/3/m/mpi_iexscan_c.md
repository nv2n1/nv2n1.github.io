---
title: "MPI_Iexscan_c(3)"
name: "mpi_iexscan_c"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_iexscan_c/"
description: "MPI_Iexscan – Computes the exclusive scan (partial reductions) of data on a collection of processes in a nonblocking way"
---

<p>MPI_Iexscan – Computes the exclusive scan (partial reductions) of data on a collection of processes in a nonblocking way</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Iexscan(const void *sendbuf, void *recvbuf, int count,
MPI_Datatype datatype, MPI_Op op, MPI_Comm comm,
MPI_Request *request)
int MPI_Iexscan_c(const void *sendbuf, void *recvbuf, MPI_Count count,
MPI_Datatype datatype, MPI_Op op, MPI_Comm comm,
MPI_Request *request)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>sendbuf</b></dt> 
<dd>- starting address of send buffer (choice)</dd> 
<dt><b>count</b></dt> 
<dd>- number of elements in input buffer (non-negative integer)</dd> 
<dt><b>datatype</b></dt> 
<dd>- data type of elements of input buffer (handle)</dd> 
<dt><b>op</b></dt> 
<dd>- operation (handle)</dd> 
<dt><b>comm</b></dt> 
<dd>- intra-communicator (handle)  </dd>
</dl> <h2>OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>recvbuf</b></dt> 
<dd>- starting address of receive buffer (choice)</dd> 
<dt><b>request</b></dt> 
<dd>- communication request (handle)  </dd>
</dl> <h2>NOTES ON COLLECTIVE OPERATIONS</h2>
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
<dt><b>MPI_ERR_BUFFER</b></dt> 
<dd>- Invalid buffer pointer. Usually a null buffer where one is not valid.</dd> 
<dt><b>MPI_ERR_COMM</b></dt> 
<dd>- Invalid communicator. A common error is to use a null communicator in a call (not even allowed in <i>MPI_Comm_rank</i> ).</dd> 
<dt><b>MPI_ERR_COUNT</b></dt> 
<dd>- Invalid count argument. Count arguments must be non-negative; a count of zero is often valid.</dd> 
<dt><b>MPI_ERR_OP</b></dt> 
<dd>- Invalid operation. MPI operations (objects of type <i>MPI_Op</i> ) must either be one of the predefined operations (e.g., <i>MPI_SUM</i> ) or created with <i>MPI_Op_create</i> .  </dd> 
<dt><b>MPI_ERR_TYPE</b></dt> 
<dd>- Invalid datatype argument. Additionally, this error can occur if an uncommitted MPI_Datatype (see <i>MPI_Type_commit</i> ) is used in a communication call.</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl>
