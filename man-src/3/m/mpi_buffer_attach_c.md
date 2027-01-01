---
title: "MPI_Buffer_attach_c(3)"
name: "mpi_buffer_attach_c"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_buffer_attach_c/"
description: "MPI_Buffer_attach – Attaches a user-provided buffer for sending"
---

<p>MPI_Buffer_attach – Attaches a user-provided buffer for sending</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Buffer_attach(void *buffer, int size)
int MPI_Buffer_attach_c(void *buffer, MPI_Count size)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>buffer</b></dt> 
<dd>- initial buffer address (choice)</dd> 
<dt><b>size</b></dt> 
<dd>- buffer size, in bytes (non-negative integer)  </dd>
</dl> <h2>NOTES</h2>
<p>The size given should be the sum of the sizes of all outstanding Bsends that you intend to have, plus <i>MPI_BSEND_OVERHEAD</i> for each Bsend that you do. For the purposes of calculating size, you should use <i>MPI_Pack_size</i> .</p>
<p>In other words, in the code</p>
<pre>MPI_Buffer_attach(buffer, size);
MPI_Bsend(..., count=20, datatype=type1,  ...);
.
.
.
MPI_Bsend(..., count=40, datatype=type2, ...);</pre>
<p>the value of <i>size</i> in the <i>MPI_Buffer_attach</i> call should be greater than the value computed by</p>
<pre>MPI_Pack_size(20, type1, comm, &amp;s1);
MPI_Pack_size(40, type2, comm, &amp;s2);
size = s1 + s2 + 2 * MPI_BSEND_OVERHEAD;</pre>
<p>The <i>MPI_BSEND_OVERHEAD</i> gives the maximum amount of space that may be used in the buffer for use by the BSEND routines in using the buffer. This value is in <i>mpi.h</i> (for C) and <i>mpif.h</i> (for Fortran).</p>
 <h2>THREAD AND INTERRUPT SAFETY</h2>
<p>The user is responsible for ensuring that multiple threads do not try to update the same MPI object from different threads. This routine should not be used from within a signal handler.</p>
<p>The MPI standard defined a thread-safe interface but this does not mean that all routines may be called without any thread locks. For example, two threads must not attempt to change the contents of the same <i>MPI_Info</i> object concurrently. The user is responsible in this case for using some mechanism, such as thread locks, to ensure that only one thread at a time makes use of this routine. Because the buffer for buffered sends (e.g., <i>MPI_Bsend</i> ) is shared by all threads in a process, the user is responsible for ensuring that only one thread at a time calls this routine or <i>MPI_Buffer_detach</i> .</p>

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
</dl> <h2>SEE ALSO</h2>
<p>MPI_Buffer_detach, MPI_Bsend</p>
