---
title: "MPI_Bsend_c(3)"
name: "mpi_bsend_c"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_bsend_c/"
description: "MPI_Bsend – Basic send with user-provided buffering"
---

<p>MPI_Bsend – Basic send with user-provided buffering</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Bsend(const void *buf, int count, MPI_Datatype datatype, int dest,
int tag, MPI_Comm comm)
int MPI_Bsend_c(const void *buf, MPI_Count count, MPI_Datatype datatype,
int dest, int tag, MPI_Comm comm)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>buf</b></dt> 
<dd>- initial address of send buffer (choice)</dd> 
<dt><b>count</b></dt> 
<dd>- number of elements in send buffer (non-negative integer)</dd> 
<dt><b>datatype</b></dt> 
<dd>- datatype of each send buffer element (handle)</dd> 
<dt><b>dest</b></dt> 
<dd>- rank of destination (integer)</dd> 
<dt><b>tag</b></dt> 
<dd>- message tag (integer)</dd> 
<dt><b>comm</b></dt> 
<dd>- communicator (handle)  </dd>
</dl> <h2>NOTES</h2>
<p>This send is provided as a convenience function; it allows the user to send messages without worring about where they are buffered (because the user <b>must</b> have provided buffer space with <i>MPI_Buffer_attach</i> ).</p>
<p>In deciding how much buffer space to allocate, remember that the buffer space is not available for reuse by subsequent <i>MPI_Bsend</i> s unless you are certain that the message has been received (not just that it should have been received). For example, this code does not allocate enough buffer space</p>
<pre>MPI_Buffer_attach(b, n*sizeof(double) + MPI_BSEND_OVERHEAD);
for (i=0; i&lt;m; i++) {
MPI_Bsend(buf, n, MPI_DOUBLE, ...);
}</pre>
<p>because only enough buffer space is provided for a single send, and the loop may start a second <i>MPI_Bsend</i> before the first is done making use of the buffer.</p>
<p>In C, you can force the messages to be delivered by</p>
<pre>MPI_Buffer_detach(&amp;b, &amp;n);
MPI_Buffer_attach(b, n);</pre>
<p>(The <i>MPI_Buffer_detach</i> will not complete until all buffered messages are delivered.)</p>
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
<dt><b>MPI_ERR_RANK</b></dt> 
<dd>- Invalid source or destination rank. Ranks must be between zero and the size of the communicator minus one; ranks in a receive ( <i>MPI_Recv</i> , <i>MPI_Irecv</i> , <i>MPI_Sendrecv</i> , etc.) may also be <i>MPI_ANY_SOURCE</i> .  </dd> 
<dt><b>MPI_ERR_TAG</b></dt> 
<dd>- Invalid tag argument. Tags must be non-negative; tags in a receive ( <i>MPI_Recv</i> , <i>MPI_Irecv</i> , <i>MPI_Sendrecv</i> , etc.) may also be <i>MPI_ANY_TAG</i> . The largest tag value is available through the the attribute <i>MPI_TAG_UB</i> .  </dd> 
<dt><b>MPI_ERR_TYPE</b></dt> 
<dd>- Invalid datatype argument. Additionally, this error can occur if an uncommitted MPI_Datatype (see <i>MPI_Type_commit</i> ) is used in a communication call.</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>MPI_Buffer_attach, MPI_Ibsend, MPI_Bsend_init</p>
