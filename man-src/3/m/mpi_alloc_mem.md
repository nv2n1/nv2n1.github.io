---
title: "MPI_Alloc_mem(3)"
name: "mpi_alloc_mem"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_alloc_mem/"
description: "MPI_Alloc_mem – Allocate memory for message passing and RMA"
---

<p>MPI_Alloc_mem – Allocate memory for message passing and RMA</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Alloc_mem(MPI_Aint size, MPI_Info info, void *baseptr)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>size</b></dt> 
<dd>- size of memory segment in bytes (non-negative integer)</dd> 
<dt><b>info</b></dt> 
<dd>- info argument (handle)  </dd>
</dl> <h2>OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>baseptr</b></dt> 
<dd>- pointer to beginning of memory segment allocated (choice)  </dd>
</dl> <h2>NOTES</h2>
<p>Using this routine from Fortran requires that the Fortran compiler accept a common pointer extension. See Section 4.11 (Memory Allocation) in the MPI-2 standard for more information and examples.</p>
<p>Also note that while <i>baseptr</i> is a <i>void *</i> type, this is simply to allow easy use of any pointer object for this parameter. In fact, this argument is really a <i>void **</i> type, that is, a pointer to a pointer.</p>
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
<dt><b>MPI_ERR_INFO</b></dt> 
<dd>- Invalid Info</dd> 
<dt><b>MPI_ERR_NO_MEM</b></dt> 
<dd>- Insufficient memory available for allocation by <i>MPI_Alloc_mem</i>  </dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl>
