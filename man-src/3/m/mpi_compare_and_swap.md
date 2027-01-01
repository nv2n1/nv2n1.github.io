---
title: "MPI_Compare_and_swap(3)"
name: "mpi_compare_and_swap"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_compare_and_swap/"
description: "MPI_Compare_and_swap – Perform one-sided atomic compare-and-swap."
---

<p>MPI_Compare_and_swap – Perform one-sided atomic compare-and-swap.</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Compare_and_swap(const void *origin_addr, const void *compare_addr,
void *result_addr, MPI_Datatype datatype,
int target_rank, MPI_Aint target_disp, MPI_Win win)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>origin_addr</b></dt> 
<dd>- initial address of buffer (choice)</dd> 
<dt><b>compare_addr</b></dt> 
<dd>- initial address of compare buffer (choice)</dd> 
<dt><b>datatype</b></dt> 
<dd>- datatype of the element in all buffers (handle)</dd> 
<dt><b>target_rank</b></dt> 
<dd>- rank of target (non-negative integer)</dd> 
<dt><b>target_disp</b></dt> 
<dd>- displacement from start of window to beginning of target buffer (non-negative integer)</dd> 
<dt><b>win</b></dt> 
<dd>- window object (handle)  </dd>
</dl> <h2>OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>result_addr</b></dt> 
<dd>- initial address of result buffer (choice)  </dd>
</dl> <h2>NOTES</h2>
<p>This operation is atomic with respect to other &quot;accumulate&quot; operations.</p>
<p>The parameter datatype must belong to one of the following categories of predefined datatypes: C integer, Fortran integer, Logical, Multi-language types, or Byte as specified in Section 5.9.2 on page 176. The origin and result buffers (origin_addr and result_addr) must be disjoint.</p>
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
<dt><b>MPI_ERR_DISP</b></dt> 
<dd>-</dd> 
<dt><b>MPI_ERR_RANK</b></dt> 
<dd>- Invalid source or destination rank. Ranks must be between zero and the size of the communicator minus one; ranks in a receive ( <i>MPI_Recv</i> , <i>MPI_Irecv</i> , <i>MPI_Sendrecv</i> , etc.) may also be <i>MPI_ANY_SOURCE</i> .  </dd> 
<dt><b>MPI_ERR_WIN</b></dt> 
<dd>- Invalid MPI window object</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl>
