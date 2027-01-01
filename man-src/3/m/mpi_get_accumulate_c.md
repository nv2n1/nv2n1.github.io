---
title: "MPI_Get_accumulate_c(3)"
name: "mpi_get_accumulate_c"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_get_accumulate_c/"
description: "MPI_Get_accumulate – Perform an atomic, one-sided read-and-accumulate operation"
---

<p>MPI_Get_accumulate – Perform an atomic, one-sided read-and-accumulate operation</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Get_accumulate(const void *origin_addr, int origin_count,
MPI_Datatype origin_datatype, void *result_addr,
int result_count, MPI_Datatype result_datatype,
int target_rank, MPI_Aint target_disp, int target_count,
MPI_Datatype target_datatype, MPI_Op op, MPI_Win win)
int MPI_Get_accumulate_c(const void *origin_addr, MPI_Count origin_count,
MPI_Datatype origin_datatype, void *result_addr,
MPI_Count result_count, MPI_Datatype result_datatype,
int target_rank, MPI_Aint target_disp,
MPI_Count target_count, MPI_Datatype target_datatype,
MPI_Op op, MPI_Win win)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>origin_addr</b></dt> 
<dd>- initial address of buffer (choice)</dd> 
<dt><b>origin_count</b></dt> 
<dd>- number of entries in origin buffer (non-negative integer)</dd> 
<dt><b>origin_datatype</b></dt> 
<dd>- datatype of each entry in origin buffer (handle)</dd> 
<dt><b>result_count</b></dt> 
<dd>- number of entries in result buffer (non-negative integer)</dd> 
<dt><b>result_datatype</b></dt> 
<dd>- datatype of each entry in result buffer (handle)</dd> 
<dt><b>target_rank</b></dt> 
<dd>- rank of target (non-negative integer)</dd> 
<dt><b>target_disp</b></dt> 
<dd>- displacement from start of window to beginning of target buffer (non-negative integer)</dd> 
<dt><b>target_count</b></dt> 
<dd>- number of entries in target buffer (non-negative integer)</dd> 
<dt><b>target_datatype</b></dt> 
<dd>- datatype of each entry in target buffer (handle)</dd> 
<dt><b>op</b></dt> 
<dd>- reduce operation (handle)</dd> 
<dt><b>win</b></dt> 
<dd>- window object (handle)  </dd>
</dl> <h2>OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>result_addr</b></dt> 
<dd>- initial address of result buffer (choice)  </dd>
</dl> <h2>NOTES</h2>
<p>This operations is atomic with respect to other &quot;accumulate&quot; operations.</p>
<p>The get and accumulate steps are executed atomically for each basic element in the datatype (see MPI 3.0 Section 11.7 for details). The predefined operation <i>MPI_REPLACE</i> provides fetch-and-set behavior.</p>
<p>The origin and result buffers (origin_addr and result_addr) must be disjoint. Each datatype argument must be a predefined datatype or a derived datatype where all basic components are of the same predefined datatype. All datatype arguments must be constructed from the same predefined datatype. The operation op applies to elements of that predefined type. target_datatype must not specify overlapping entries, and the target buffer must fit in the target window or in attached memory in a dynamic window.</p>
<p>Any of the predefined operations for <i>MPI_Reduce</i> , as well as <i>MPI_NO_OP</i> or <i>MPI_REPLACE</i> can be specified as op. User-defined functions cannot be used. A new predefined operation, <i>MPI_NO_OP</i> , is defined. It corresponds to the associative function f (a, b) = a; i.e., the current value in the target memory is returned in the result buffer at the origin and no operation is performed on the target buffer. <i>MPI_NO_OP</i> can be used only in <i>MPI_Get_accumulate</i> , <i>MPI_Rget_accumulate</i> , and <i>MPI_Fetch_and_op</i> . <i>MPI_NO_OP</i> cannot be used in <i>MPI_Accumulate</i> , <i>MPI_Raccumulate</i> , or collective reduction operations, such as <i>MPI_Reduce</i> and others.</p>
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
<dt><b>MPI_ERR_COUNT</b></dt> 
<dd>- Invalid count argument. Count arguments must be non-negative; a count of zero is often valid.</dd> 
<dt><b>MPI_ERR_DISP</b></dt> 
<dd>-</dd> 
<dt><b>MPI_ERR_RANK</b></dt> 
<dd>- Invalid source or destination rank. Ranks must be between zero and the size of the communicator minus one; ranks in a receive ( <i>MPI_Recv</i> , <i>MPI_Irecv</i> , <i>MPI_Sendrecv</i> , etc.) may also be <i>MPI_ANY_SOURCE</i> .  </dd> 
<dt><b>MPI_ERR_TYPE</b></dt> 
<dd>- Invalid datatype argument. Additionally, this error can occur if an uncommitted MPI_Datatype (see <i>MPI_Type_commit</i> ) is used in a communication call.</dd> 
<dt><b>MPI_ERR_WIN</b></dt> 
<dd>- Invalid MPI window object</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>MPI_Rget_accumulate MPI_Fetch_and_op</p>
