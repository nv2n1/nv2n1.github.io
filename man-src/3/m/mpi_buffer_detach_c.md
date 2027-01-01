---
title: "MPI_Buffer_detach_c(3)"
name: "mpi_buffer_detach_c"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_buffer_detach_c/"
description: "MPI_Buffer_detach – Removes an existing buffer (for use in MPI_Bsend etc)"
---

<p>MPI_Buffer_detach – Removes an existing buffer (for use in MPI_Bsend etc)</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Buffer_detach(void *buffer_addr, int *size)
int MPI_Buffer_detach_c(void *buffer_addr, MPI_Count *size)</code></pre><h2>OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>buffer_addr</b></dt> 
<dd>- initial buffer address (choice)</dd> 
<dt><b>size</b></dt> 
<dd>- buffer size, in bytes (integer)  </dd>
</dl> <h2>NOTES</h2>
<p>The reason that <i>MPI_Buffer_detach</i> returns the address and size of the buffer being detached is to allow nested libraries to replace and restore the buffer. For example, consider</p>

<pre>int size, mysize, idummy;
void *ptr, *myptr, *dummy;
MPI_Buffer_detach(&amp;ptr, &amp;size);
MPI_Buffer_attach(myptr, mysize);
.
.
.
.
.
.
library code ...
.
.
.
MPI_Buffer_detach(&amp;dummy, &amp;idummy);
MPI_Buffer_attach(ptr, size);</pre>

<p>This is much like the action of the Unix signal routine and has the same strengths (it is simple) and weaknesses (it only works for nested usages).</p>
<p>Note that for this approach to work, MPI_Buffer_detach must return MPI_SUCCESS even when there is no buffer to detach. In that case, it returns a size of zero. The MPI 1.1 standard for <i>MPI_BUFFER_DETACH</i> contains the text</p>

<pre>The statements made in this section describe the behavior of MPI for
buffered-mode sends. When no buffer is currently associated, MPI behaves
as if a zero-sized buffer is associated with the process.</pre>

<p>This could be read as applying only to the various Bsend routines. This implementation takes the position that this applies to <i>MPI_BUFFER_DETACH</i> as well.</p>
 <h2>THREAD AND INTERRUPT SAFETY</h2>
<p>The user is responsible for ensuring that multiple threads do not try to update the same MPI object from different threads. This routine should not be used from within a signal handler.</p>
<p>The MPI standard defined a thread-safe interface but this does not mean that all routines may be called without any thread locks. For example, two threads must not attempt to change the contents of the same <i>MPI_Info</i> object concurrently. The user is responsible in this case for using some mechanism, such as thread locks, to ensure that only one thread at a time makes use of this routine. Because the buffer for buffered sends (e.g., <i>MPI_Bsend</i> ) is shared by all threads in a process, the user is responsible for ensuring that only one thread at a time calls this routine or <i>MPI_Buffer_attach</i> .</p>

 <h2>NOTES FOR FORTRAN</h2>
<p>All MPI routines in Fortran (except for <i>MPI_WTIME</i> and <i>MPI_WTICK</i> ) have an additional argument <i>ierr</i> at the end of the argument list. <i>ierr</i> is an integer and has the same meaning as the return value of the routine in C. In Fortran, MPI routines are subroutines, and are invoked with the <i>call</i> statement.</p>
<p>All MPI objects (e.g., <i>MPI_Datatype</i> , <i>MPI_Comm</i> ) are of type <i>INTEGER</i> in Fortran.</p>
<p>The Fortran binding for this routine is different. Because Fortran does not have pointers, it is impossible to provide a way to use the output of this routine to exchange buffers. In this case, only the size field is set.</p>
 <h2>NOTES FOR C</h2>
<p>Even though the <i>bufferptr</i> argument is declared as <i>void *</i> , it is really the address of a void pointer. See the rationale in the standard for more details.</p>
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
<p>MPI_Buffer_attach</p>
