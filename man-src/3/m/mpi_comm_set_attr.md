---
title: "MPI_Comm_set_attr(3)"
name: "mpi_comm_set_attr"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_comm_set_attr/"
description: "MPI_Comm_set_attr – Stores attribute value associated with a key"
---

<p>MPI_Comm_set_attr – Stores attribute value associated with a key</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Comm_set_attr(MPI_Comm comm, int comm_keyval, void *attribute_val)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>comm</b></dt> 
<dd>- communicator to which attribute will be attached (handle)</dd> 
<dt><b>comm_keyval</b></dt> 
<dd>- key value (integer)</dd> 
<dt><b>attribute_val</b></dt> 
<dd>- attribute value (None)  </dd>
</dl> <h2>NOTES</h2>
<p>Values of the permanent attributes <i>MPI_TAG_UB</i> , <i>MPI_HOST</i> , <i>MPI_IO</i> , <i>MPI_WTIME_IS_GLOBAL</i> , <i>MPI_UNIVERSE_SIZE</i> , <i>MPI_LASTUSEDCODE</i> , and <i>MPI_APPNUM</i> may not be changed.</p>
<p>The type of the attribute value depends on whether C, C++, or Fortran is being used. In C and C++, an attribute value is a pointer ( <i>void *</i> ); in Fortran, it is an address-sized integer.</p>
<p>If an attribute is already present, the delete function (specified when the corresponding keyval was created) will be called.</p>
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
<dt><b>MPI_ERR_COMM</b></dt> 
<dd>- Invalid communicator. A common error is to use a null communicator in a call (not even allowed in <i>MPI_Comm_rank</i> ).</dd> 
<dt><b>MPI_ERR_KEYVAL</b></dt> 
<dd>- Invalid keyval</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>MPI_Comm_create_keyval, MPI_Comm_delete_attr</p>
