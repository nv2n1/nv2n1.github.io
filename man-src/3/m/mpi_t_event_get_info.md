---
title: "MPI_T_event_get_info(3)"
name: "mpi_t_event_get_info"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_t_event_get_info/"
description: "MPI_T_event_get_info – Returns additional information about a specific event type"
---

<p>MPI_T_event_get_info – Returns additional information about a specific event type</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_T_event_get_info(int event_index, char *name, int *name_len,
int *verbosity, MPI_Datatype array_of_datatypes[],
MPI_Aint array_of_displacements[], int *num_elements,
MPI_T_enum *enumtype, MPI_Info *info, char *desc,
int *desc_len, int *bind)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>event_index</b></dt> 
<dd>- index of the event type to be queried between $0$ and $num_events-1$ (integer)  </dd>
</dl> <h2>INPUT/OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>name_len</b></dt> 
<dd>- length of the string and/or buffer for name (integer)</dd> 
<dt><b>num_elements</b></dt> 
<dd>- length of array\\_of\\_datatypes and array\\_of\\_displacements arrays (non-negative integer)</dd> 
<dt><b>desc_len</b></dt> 
<dd>- length of the string and/or buffer for desc (integer)  </dd>
</dl> <h2>OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>name</b></dt> 
<dd>- buffer to return the string containing the name of the event type (string)</dd> 
<dt><b>verbosity</b></dt> 
<dd>- verbosity level of this event type (integer)</dd> 
<dt><b>array_of_datatypes</b></dt> 
<dd>- array of mpi basic datatypes used to encode the event data (handle)</dd> 
<dt><b>array_of_displacements</b></dt> 
<dd>- array of byte displacements of the elements in the event buffer (non-negative integer)</dd> 
<dt><b>enumtype</b></dt> 
<dd>- optional descriptor for enumeration information (handle)</dd> 
<dt><b>info</b></dt> 
<dd>- optional info object (handle)</dd> 
<dt><b>desc</b></dt> 
<dd>- buffer to return the string containing a description of the event type (string)</dd> 
<dt><b>bind</b></dt> 
<dd>- type of mpi object to which an event of this type must be bound (integer)  </dd>
</dl> <h2>THREAD AND INTERRUPT SAFETY</h2>
<p>This routine is thread-safe. This means that this routine may be safely used by multiple threads without the need for any user-provided thread locks. However, the routine is not interrupt safe. Typically, this is due to the use of memory allocation routines such as <i>malloc</i> or other non-MPICH runtime routines that are themselves not interrupt-safe.</p>
 <h2>ERRORS</h2>
<p>All MPI routines (except <i>MPI_Wtime</i> and <i>MPI_Wtick</i> ) return an error value; C routines as the value of the function and Fortran routines in the last argument. Before the value is returned, the current MPI error handler is called. By default, this error handler aborts the MPI job. The error handler may be changed with <i>MPI_Comm_set_errhandler</i> (for communicators), <i>MPI_File_set_errhandler</i> (for files), and <i>MPI_Win_set_errhandler</i> (for RMA windows). The MPI-1 routine <i>MPI_Errhandler_set</i> may be used but its use is deprecated. The predefined error handler <i>MPI_ERRORS_RETURN</i> may be used to cause error values to be returned. Note that MPI does <b>not</b> guarantee that an MPI program can continue past an error; however, MPI implementations will attempt to continue whenever possible.</p>

<dl> 
<dt><b>MPI_SUCCESS</b></dt> 
<dd>- No error; MPI routine completed successfully.</dd> 
<dt><b>MPI_T_ERR_INVALID</b></dt> 
<dd>- Invalid use of the interface or bad parameter values(s).</dd> 
<dt><b>MPI_T_ERR_INVALID_INDEX</b></dt> 
<dd>- Index is invalid or has been deleted.</dd> 
<dt><b>MPI_T_ERR_NOT_INITIALIZED</b></dt> 
<dd>- The MPI tool information interface is not initialized.</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl>
