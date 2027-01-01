---
title: "MPI_Waitsome(3)"
name: "mpi_waitsome"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_waitsome/"
description: "MPI_Waitsome – Waits for some given MPI Requests to complete"
---

<p>MPI_Waitsome – Waits for some given MPI Requests to complete</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Waitsome(int incount, MPI_Request array_of_requests[], int *outcount,
int array_of_indices[], MPI_Status *array_of_statuses)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>incount</b></dt> 
<dd>- length of array_of_requests (non-negative integer)  </dd>
</dl> <h2>INPUT/OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>array_of_requests</b></dt> 
<dd>- array of requests (handle)  </dd>
</dl> <h2>OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>outcount</b></dt> 
<dd>- number of completed requests (integer)</dd> 
<dt><b>array_of_indices</b></dt> 
<dd>- array of indices of operations that completed (integer)</dd> 
<dt><b>array_of_statuses</b></dt> 
<dd>- array of status objects for operations that completed (Status)  </dd>
</dl> <h2>NOTES</h2>
<p>The array of indices are in the range <i>0</i> to <i>incount - 1</i> for C and in the range <i>1</i> to <i>incount</i> for Fortran.</p>
<p>Null requests are ignored; if all requests are null, then the routine returns with <i>outcount</i> set to <i>MPI_UNDEFINED</i> .</p>

<p>While it is possible to list a request handle more than once in the array_of_requests, such an action is considered erroneous and may cause the program to unexecpectedly terminate or produce incorrect results.</p>
<p><i>MPI_Waitsome</i> provides an interface much like the Unix <i>select</i> or <i>poll</i> calls and, in a high qualilty implementation, indicates all of the requests that have completed when <i>MPI_Waitsome</i> is called. However, <i>MPI_Waitsome</i> only guarantees that at least one request has completed; there is no guarantee that <b>all</b> completed requests will be returned, or that the entries in <i>array_of_indices</i> will be in increasing order. Also, requests that are completed while <i>MPI_Waitsome</i> is executing may or may not be returned, depending on the timing of the completion of the message.</p>
 <h2>NOTES ON THE MPI_STATUS ARGUMENT</h2>
<p>The <i>MPI_ERROR</i> field of the status return is only set if the return from the MPI routine is <i>MPI_ERR_IN_STATUS</i> . That error class is only returned by the routines that take an array of status arguments ( <i>MPI_Testall</i> , <i>MPI_Testsome</i> , <i>MPI_Waitall</i> , and <i>MPI_Waitsome</i> ). In all other cases, the value of the <i>MPI_ERROR</i> field in the status is unchanged. See section 3.2.5 in the MPI-1.1 specification for the exact text.</p>
<p>For send operations, the only use of status is for <i>MPI_Test_cancelled</i> or in the case that there is an error in one of the four routines that may return the error class <i>MPI_ERR_IN_STATUS</i> , in which case the <i>MPI_ERROR</i> field of status will be set. In that case, the value will be set to <i>MPI_SUCCESS</i> for any send or receive operation that completed successfully, or <i>MPI_ERR_PENDING</i> for any operation which has neither failed nor completed.</p>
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
<dt><b>MPI_ERR_COUNT</b></dt> 
<dd>- Invalid count argument. Count arguments must be non-negative; a count of zero is often valid.</dd> 
<dt><b>MPI_ERR_REQUEST</b></dt> 
<dd>- Invalid <i>MPI_Request</i> . Either null or, in the case of a <i>MPI_Start</i> or <i>MPI_Startall</i> , not a persistent request.</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl>
