---
title: "MPI_Allgatherv_c(3)"
name: "mpi_allgatherv_c"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_allgatherv_c/"
description: "MPI_Allgatherv – Gathers data from all tasks and deliver the combined data to all tasks"
---

<p>MPI_Allgatherv – Gathers data from all tasks and deliver the combined data to all tasks</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Allgatherv(const void *sendbuf, int sendcount, MPI_Datatype sendtype,
void *recvbuf, const int recvcounts[], const int displs[],
MPI_Datatype recvtype, MPI_Comm comm)
int MPI_Allgatherv_c(const void *sendbuf, MPI_Count sendcount,
MPI_Datatype sendtype, void *recvbuf,
const MPI_Count recvcounts[], const MPI_Aint displs[],
MPI_Datatype recvtype, MPI_Comm comm)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>sendbuf</b></dt> 
<dd>- starting address of send buffer (choice)</dd> 
<dt><b>sendcount</b></dt> 
<dd>- number of elements in send buffer (non-negative integer)</dd> 
<dt><b>sendtype</b></dt> 
<dd>- data type of send buffer elements (handle)</dd> 
<dt><b>recvcounts</b></dt> 
<dd>- non-negative integer array (of length group size) containing the number of elements that are received from each process (non-negative integer)</dd> 
<dt><b>displs</b></dt> 
<dd>- integer array (of length group size). Entry i specifies the displacement (relative to recvbuf) at which to place the incoming data from process i (integer)</dd> 
<dt><b>recvtype</b></dt> 
<dd>- data type of receive buffer elements (handle)</dd> 
<dt><b>comm</b></dt> 
<dd>- communicator (handle)  </dd>
</dl> <h2>OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>recvbuf</b></dt> 
<dd>- address of receive buffer (choice)  </dd>
</dl> <h2>NOTES</h2>
<p>The MPI standard (1.0 and 1.1) says that</p>

<p>The jth block of data sent from each process is received by every process and placed in the jth block of the buffer <i>recvbuf</i> .</p>

<p>This is misleading; a better description is</p>

<p>The block of data sent from the jth process is received by every process and placed in the jth block of the buffer <i>recvbuf</i> .</p>

<p>This text was suggested by Rajeev Thakur, and has been adopted as a clarification to the MPI standard by the MPI-Forum.</p>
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
<dt><b>MPI_ERR_BUFFER</b></dt> 
<dd>- Invalid buffer pointer. Usually a null buffer where one is not valid.</dd> 
<dt><b>MPI_ERR_COMM</b></dt> 
<dd>- Invalid communicator. A common error is to use a null communicator in a call (not even allowed in <i>MPI_Comm_rank</i> ).</dd> 
<dt><b>MPI_ERR_COUNT</b></dt> 
<dd>- Invalid count argument. Count arguments must be non-negative; a count of zero is often valid.</dd> 
<dt><b>MPI_ERR_TYPE</b></dt> 
<dd>- Invalid datatype argument. Additionally, this error can occur if an uncommitted MPI_Datatype (see <i>MPI_Type_commit</i> ) is used in a communication call.</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl>
