---
title: "MPI_Intercomm_create_from_groups(3)"
name: "mpi_intercomm_create_from_groups"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_intercomm_create_from_groups/"
description: "MPI_Intercomm_create_from_groups – Create an intercommuncator from local and remote groups"
---

<p>MPI_Intercomm_create_from_groups – Create an intercommuncator from local and remote groups</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Intercomm_create_from_groups(MPI_Group local_group, int local_leader,
MPI_Group remote_group, int remote_leader,
const char *stringtag, MPI_Info info,
MPI_Errhandler errhandler,
MPI_Comm *newintercomm)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>local_group</b></dt> 
<dd>- local group (handle)</dd> 
<dt><b>local_leader</b></dt> 
<dd>- rank of local group leader in local_group (integer)</dd> 
<dt><b>remote_group</b></dt> 
<dd>- remote group, significant only at local_leader (handle)</dd> 
<dt><b>remote_leader</b></dt> 
<dd>- rank of remote group leader in remote_group, significant only at local_leader (integer)</dd> 
<dt><b>stringtag</b></dt> 
<dd>- unique identifier for this operation (string)</dd> 
<dt><b>info</b></dt> 
<dd>- info object (handle)</dd> 
<dt><b>errhandler</b></dt> 
<dd>- error handler to be attached to new inter-communicator (handle)  </dd>
</dl> <h2>OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>newintercomm</b></dt> 
<dd>- new inter-communicator (handle)  </dd>
</dl> <h2>THREAD AND INTERRUPT SAFETY</h2>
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
<dt><b>MPI_ERR_GROUP</b></dt> 
<dd>- Null or invalid group passed to function.</dd> 
<dt><b>MPI_ERR_INFO</b></dt> 
<dd>- Invalid Info</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl>
