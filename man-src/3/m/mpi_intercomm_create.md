---
title: "MPI_Intercomm_create(3)"
name: "mpi_intercomm_create"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_intercomm_create/"
description: "MPI_Intercomm_create – Creates an intercommuncator from two intracommunicators"
---

<p>MPI_Intercomm_create – Creates an intercommuncator from two intracommunicators</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Intercomm_create(MPI_Comm local_comm, int local_leader,
MPI_Comm peer_comm, int remote_leader, int tag,
MPI_Comm *newintercomm)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>local_comm</b></dt> 
<dd>- local intra-communicator (handle)</dd> 
<dt><b>local_leader</b></dt> 
<dd>- rank of local group leader in local_comm (integer)</dd> 
<dt><b>peer_comm</b></dt> 
<dd>- `peer communicator; significant only at the local_leader (handle)</dd> 
<dt><b>remote_leader</b></dt> 
<dd>- rank of remote group leader in peer_comm; significant only at the local_leader (integer)</dd> 
<dt><b>tag</b></dt> 
<dd>- tag (integer)  </dd>
</dl> <h2>OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>newintercomm</b></dt> 
<dd>- new inter-communicator (handle)  </dd>
</dl> <h2>NOTES</h2>
<p><i>peer_comm</i> is significant only for the process designated the <i>local_leader</i> in the <i>local_comm</i> .</p>

<p>The MPI 1.1 Standard contains two mutually exclusive comments on the input intercommunicators. One says that their respective groups must be disjoint; the other that the leaders can be the same process. After some discussion by the MPI Forum, it has been decided that the groups must be disjoint. Note that the <b>reason</b> given for this in the standard is <b>not</b> the reason for this choice; rather, the <b>other</b> operations on intercommunicators (like <i>MPI_Intercomm_merge</i> ) do not make sense if the groups are not disjoint.</p>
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
<dt><b>MPI_ERR_COMM</b></dt> 
<dd>- Invalid communicator. A common error is to use a null communicator in a call (not even allowed in <i>MPI_Comm_rank</i> ).</dd> 
<dt><b>MPI_ERR_TAG</b></dt> 
<dd>- Invalid tag argument. Tags must be non-negative; tags in a receive ( <i>MPI_Recv</i> , <i>MPI_Irecv</i> , <i>MPI_Sendrecv</i> , etc.) may also be <i>MPI_ANY_TAG</i> . The largest tag value is available through the the attribute <i>MPI_TAG_UB</i> .  </dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>MPI_Intercomm_merge, MPI_Comm_free, MPI_Comm_remote_group, MPI_Comm_remote_size</p>
