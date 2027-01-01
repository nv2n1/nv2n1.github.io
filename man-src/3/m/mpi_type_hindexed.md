---
title: "MPI_Type_hindexed(3)"
name: "mpi_type_hindexed"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_type_hindexed/"
description: "MPI_Type_hindexed – Creates an indexed datatype with offsets in bytes"
---

<p>MPI_Type_hindexed – Creates an indexed datatype with offsets in bytes</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Type_hindexed(int count, int array_of_blocklengths[],
MPI_Aint array_of_displacements[], MPI_Datatype oldtype,
MPI_Datatype *newtype)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>count</b></dt> 
<dd>- number of blocks -- also number of entries in array_of_displacements and array_of_blocklengths (non-negative integer)</dd> 
<dt><b>array_of_blocklengths</b></dt> 
<dd>- number of elements in each block (non-negative integer)</dd> 
<dt><b>array_of_displacements</b></dt> 
<dd>- byte displacement of each block (integer)</dd> 
<dt><b>oldtype</b></dt> 
<dd>- old datatype (handle)  </dd>
</dl> <h2>OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>newtype</b></dt> 
<dd>- new datatype (handle)  </dd>
</dl> <h2>REMOVED FUNCTION</h2>
<p>The current MPI standard defines this routine as removed. The user should use the replacement routine. The replacement for this routine is <i>MPI_Type_create_hindexed</i> .</p>

 <h2>THREAD AND INTERRUPT SAFETY</h2>
<p>This routine is thread-safe. This means that this routine may be safely used by multiple threads without the need for any user-provided thread locks. However, the routine is not interrupt safe. Typically, this is due to the use of memory allocation routines such as <i>malloc</i> or other non-MPICH runtime routines that are themselves not interrupt-safe.</p>
 <h2>NOTES FOR FORTRAN</h2>
<p>All MPI routines in Fortran (except for <i>MPI_WTIME</i> and <i>MPI_WTICK</i> ) have an additional argument <i>ierr</i> at the end of the argument list. <i>ierr</i> is an integer and has the same meaning as the return value of the routine in C. In Fortran, MPI routines are subroutines, and are invoked with the <i>call</i> statement.</p>
<p>All MPI objects (e.g., <i>MPI_Datatype</i> , <i>MPI_Comm</i> ) are of type <i>INTEGER</i> in Fortran. The array_of_displacements are displacements, and are based on a zero origin. A common error is to do something like to following</p>
<pre>integer a(100)
integer array_of_blocklengths(10), array_of_displacements(10)
do i=1,10
array_of_blocklengths(i)   = 1
10       array_of_displacements(i) = (1 + (i-1)*10) * sizeofint
call MPI_TYPE_HINDEXED(10,array_of_blocklengths,array_of_displacements,MPI_INTEGER,newtype,ierr)
call MPI_TYPE_COMMIT(newtype,ierr)
call MPI_SEND(a,1,newtype,...)</pre>
<p>expecting this to send &quot;a(1),a(11),...&quot; because the array_of_displacements have values &quot;1,11,...&quot;. Because these are <b>displacements</b> from the beginning of &quot;a&quot;, it actually sends &quot;a(1+1),a(1+11),...&quot;.</p>
<p>If you wish to consider the displacements as array_of_displacements into a Fortran array, consider declaring the Fortran array with a zero origin</p>
<pre>integer a(0:99)</pre>

 <h2>ERRORS</h2>
<p>All MPI routines (except <i>MPI_Wtime</i> and <i>MPI_Wtick</i> ) return an error value; C routines as the value of the function and Fortran routines in the last argument. Before the value is returned, the current MPI error handler is called. By default, this error handler aborts the MPI job. The error handler may be changed with <i>MPI_Comm_set_errhandler</i> (for communicators), <i>MPI_File_set_errhandler</i> (for files), and <i>MPI_Win_set_errhandler</i> (for RMA windows). The MPI-1 routine <i>MPI_Errhandler_set</i> may be used but its use is deprecated. The predefined error handler <i>MPI_ERRORS_RETURN</i> may be used to cause error values to be returned. Note that MPI does <b>not</b> guarantee that an MPI program can continue past an error; however, MPI implementations will attempt to continue whenever possible.</p>

<dl> 
<dt><b>MPI_SUCCESS</b></dt> 
<dd>- No error; MPI routine completed successfully.</dd> 
<dt><b>MPI_ERR_ARG</b></dt> 
<dd>- Invalid argument. Some argument is invalid and is not identified by a specific error class (e.g., <i>MPI_ERR_RANK</i> ).</dd> 
<dt><b>MPI_ERR_COUNT</b></dt> 
<dd>- Invalid count argument. Count arguments must be non-negative; a count of zero is often valid.</dd> 
<dt><b>MPI_ERR_TYPE</b></dt> 
<dd>- Invalid datatype argument. Additionally, this error can occur if an uncommitted MPI_Datatype (see <i>MPI_Type_commit</i> ) is used in a communication call.</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl>
