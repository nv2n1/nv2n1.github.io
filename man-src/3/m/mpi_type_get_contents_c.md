---
title: "MPI_Type_get_contents_c(3)"
name: "mpi_type_get_contents_c"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_type_get_contents_c/"
description: "MPI_Type_get_contents – get type contents"
---

<p>MPI_Type_get_contents – get type contents</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Type_get_contents(MPI_Datatype datatype, int max_integers,
int max_addresses, int max_large_counts,
int max_datatypes, int array_of_integers[],
MPI_Aint array_of_addresses[],
MPI_Count array_of_large_counts[],
MPI_Datatype array_of_datatypes[])
int MPI_Type_get_contents_c(MPI_Datatype datatype, MPI_Count max_integers,
MPI_Count max_addresses, MPI_Count max_large_counts,
MPI_Count max_datatypes, int array_of_integers[],
MPI_Aint array_of_addresses[],
MPI_Count array_of_large_counts[],
MPI_Datatype array_of_datatypes[])</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>datatype</b></dt> 
<dd>- datatype to access (handle)</dd> 
<dt><b>max_integers</b></dt> 
<dd>- number of elements in array_of_integers (non-negative integer)</dd> 
<dt><b>max_addresses</b></dt> 
<dd>- number of elements in array_of_addresses (non-negative integer)</dd> 
<dt><b>max_large_counts</b></dt> 
<dd>- number of elements in array_of_large_counts (non-negative integer)</dd> 
<dt><b>max_datatypes</b></dt> 
<dd>- number of elements in array_of_datatypes (non-negative integer)  </dd>
</dl> <h2>OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>array_of_integers</b></dt> 
<dd>- contains integer arguments used in constructing datatype (integer)</dd> 
<dt><b>array_of_addresses</b></dt> 
<dd>- contains address arguments used in constructing datatype (integer)</dd> 
<dt><b>array_of_large_counts</b></dt> 
<dd>- contains large count arguments used in constructing datatype (integer)</dd> 
<dt><b>array_of_datatypes</b></dt> 
<dd>- contains datatype arguments used in constructing datatype (handle)  </dd>
</dl> <h2>NOTES FOR FORTRAN</h2>
<p>All MPI routines in Fortran (except for <i>MPI_WTIME</i> and <i>MPI_WTICK</i> ) have an additional argument <i>ierr</i> at the end of the argument list. <i>ierr</i> is an integer and has the same meaning as the return value of the routine in C. In Fortran, MPI routines are subroutines, and are invoked with the <i>call</i> statement.</p>
<p>All MPI objects (e.g., <i>MPI_Datatype</i> , <i>MPI_Comm</i> ) are of type <i>INTEGER</i> in Fortran.</p>
 <h2>ERRORS</h2>
<p>All MPI routines (except <i>MPI_Wtime</i> and <i>MPI_Wtick</i> ) return an error value; C routines as the value of the function and Fortran routines in the last argument. Before the value is returned, the current MPI error handler is called. By default, this error handler aborts the MPI job. The error handler may be changed with <i>MPI_Comm_set_errhandler</i> (for communicators), <i>MPI_File_set_errhandler</i> (for files), and <i>MPI_Win_set_errhandler</i> (for RMA windows). The MPI-1 routine <i>MPI_Errhandler_set</i> may be used but its use is deprecated. The predefined error handler <i>MPI_ERRORS_RETURN</i> may be used to cause error values to be returned. Note that MPI does <b>not</b> guarantee that an MPI program can continue past an error; however, MPI implementations will attempt to continue whenever possible.</p>

<dl> 
<dt><b>MPI_SUCCESS</b></dt> 
<dd>- No error; MPI routine completed successfully.</dd> 
<dt><b>MPI_ERR_ARG</b></dt> 
<dd>- Invalid argument. Some argument is invalid and is not identified by a specific error class (e.g., <i>MPI_ERR_RANK</i> ).</dd> 
<dt><b>MPI_ERR_TYPE</b></dt> 
<dd>- Invalid datatype argument. Additionally, this error can occur if an uncommitted MPI_Datatype (see <i>MPI_Type_commit</i> ) is used in a communication call.</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl>
