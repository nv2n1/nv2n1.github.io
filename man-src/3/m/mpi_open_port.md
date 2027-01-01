---
title: "MPI_Open_port(3)"
name: "mpi_open_port"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_open_port/"
description: "MPI_Open_port – Establish an address that can be used to establish connections between groups of MPI processes"
---

<p>MPI_Open_port – Establish an address that can be used to establish connections between groups of MPI processes</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Open_port(MPI_Info info, char *port_name)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>info</b></dt> 
<dd>- implementation-specific information on how to establish an address (handle)  </dd>
</dl> <h2>OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>port_name</b></dt> 
<dd>- newly established port (string)  </dd>
</dl> <h2>NOTES</h2>
<p>MPI copies a system-supplied port name into <i>port_name</i> . <i>port_name</i> identifies the newly opened port and can be used by a client to contact the server. The maximum size string that may be supplied by the system is <i>MPI_MAX_PORT_NAME</i> .</p>

 <h2>RESERVED INFO KEY VALUES</h2>
<dl> 
<dt><b>ip_port</b></dt> 
<dd>- Value contains IP port number at which to establish a port.</dd> 
<dt><b>ip_address</b></dt> 
<dd>- Value contains IP address at which to establish a port. If the address is not a valid IP address of the host on which the <i>MPI_OPEN_PORT</i> call is made, the results are undefined.  </dd>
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
<dt><b>MPI_ERR_INFO</b></dt> 
<dd>- Invalid Info</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl>
