---
title: "MPIX_Comm_agree(3)"
name: "mpix_comm_agree"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpix_comm_agree/"
description: "MPIX_Comm_agree – Performs agreement operation on comm"
---

<p>MPIX_Comm_agree – Performs agreement operation on comm</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPIX_Comm_agree(MPI_Comm comm, int *flag)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>comm</b></dt> 
<dd>- communicator (handle)  </dd>
</dl> <h2>OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>flag</b></dt> 
<dd>- new communicator (logical)  </dd>
</dl> <h2>NOTES</h2>
<p>The purpose of this collective communication is to agree on the integer value flag and on the group of failed processes in comm.</p>
<p>On completion, all non-failed MPI processes have agreed to set the output integer value of flag to the result of a bitwise AND operation over the contributed input values of flag. If comm is an intercommunicator, the value of flagis a bitwise AND operation over the values contributed by the remote group.</p>
<p>When an MPI process fails before contributing to the operation, the flag is computed ignoring its contribution, and MPIX_Comm_agree raises an error of class MPI_ERR_PROC_FAILED. However, if all MPI processes have acknowledged this failure priorto the call to MPIX_Comm_agree, using MPIX_Comm_failure_ack, the error related to this failure is not raised. When an error of class MPI_ERR_PROC_FAILED is raised, it is consistently raised at allMPI processes, in both the local and remote groups (if applicable).</p>
<p>After MPIX_Comm_agree raised an error of class MPI_ERR_PROC_FAILED, a subse-quent call to MPIX_Comm_failure_ack on comm acknowledges the failure of every MPI process that didn <i>t contribute to the computation offlag.</i></p>
 <h2>THREAD AND INTERRUPT SAFETY</h2>
<p>This routine is thread-safe. This means that this routine may be safely used by multiple threads without the need for any user-provided thread locks. However, the routine is not interrupt safe. Typically, this is due to the use of memory allocation routines such as malloc <i>or other non-MPICH runtime routines that are themselves not interrupt-safe.</i></p>
 <h2>NOTES FOR FORTRAN</h2>
<p>All MPI routines in Fortran (except for MPI_WTIME <i>and</i> MPI_WTICK <i>) have</i> an additional argument ierr <i>at the end of the argument list.</i> ierr <i>is an integer and has the same meaning as the return value of the routine</i> in C. In Fortran, MPI routines are subroutines, and are invoked with the call <i>statement.</i></p>
<p>All MPI objects (e.g., MPI_Datatype <i>,</i> MPI_Comm <i>) are of type</i> INTEGER <i>in Fortran.</i></p>
 <h2>ERRORS</h2>
<p>All MPI routines (except MPI_Wtime <i>and</i> MPI_Wtick <i>) return an error value;</i> C routines as the value of the function and Fortran routines in the last argument. Before the value is returned, the current MPI error handler is called. By default, this error handler aborts the MPI job. The error handler may be changed with MPI_Comm_set_errhandler <i>(for communicators),</i> MPI_File_set_errhandler <i>(for files), and</i> MPI_Win_set_errhandler <i>(for</i> RMA windows). The MPI-1 routine MPI_Errhandler_set <i>may be used but</i> its use is deprecated. The predefined error handler MPI_ERRORS_RETURN <i>may be used to cause error values to be returned.</i> Note that MPI does <b>not</b> guarantee that an MPI program can continue past an error; however, MPI implementations will attempt to continue whenever possible.</p>

<dl> 
<dt><b>MPI_SUCCESS</b></dt> 
<dd>- No error; MPI routine completed successfully.</dd> 
<dt><b>MPI_ERR_ARG</b></dt> 
<dd>- Invalid argument. Some argument is invalid and is not identified by a specific error class (e.g., MPI_ERR_RANK <i>).</i></dd> 
<dt><b>MPI_ERR_COMM</b></dt> 
<dd>- Invalid communicator. A common error is to use a null communicator in a call (not even allowed in MPI_Comm_rank <i>).</i></dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use MPI_Error_string <i>to get more information</i> about this error code.  </dd>
</dl>
