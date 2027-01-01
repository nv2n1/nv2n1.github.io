---
title: "MPI_Win_get_attr(3)"
name: "mpi_win_get_attr"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_win_get_attr/"
description: "MPI_Win_get_attr – Get attribute cached on an MPI window object"
---

<p>MPI_Win_get_attr – Get attribute cached on an MPI window object</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Win_get_attr(MPI_Win win, int win_keyval, void *attribute_val,
int *flag)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>win</b></dt> 
<dd>- window to which the attribute is attached (handle)</dd> 
<dt><b>win_keyval</b></dt> 
<dd>- key value (integer)  </dd>
</dl> <h2>OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>attribute_val</b></dt> 
<dd>- attribute value, unless flag = false (None)</dd> 
<dt><b>flag</b></dt> 
<dd>- false if no attribute is associated with the key (logical)  </dd>
</dl> <h2>NOTES</h2>
<p>The following attributes are predefined for all MPI Window objects:</p>

<dl> 
<dt><b>MPI_WIN_BASE</b></dt> 
<dd>- window base address.</dd> 
<dt><b>MPI_WIN_SIZE</b></dt> 
<dd>- window size, in bytes.</dd> 
<dt><b>MPI_WIN_DISP_UNIT</b></dt> 
<dd>- displacement unit associated with the window. <p>Attributes must be extracted from the same language as they were inserted in with <i>MPI_ATTR_PUT</i> . The notes for C and Fortran below explain why.</p>  </dd>
</dl> <h2>THREAD AND INTERRUPT SAFETY</h2>
<p>This routine is thread-safe. This means that this routine may be safely used by multiple threads without the need for any user-provided thread locks. However, the routine is not interrupt safe. Typically, this is due to the use of memory allocation routines such as <i>malloc</i> or other non-MPICH runtime routines that are themselves not interrupt-safe.</p>
 <h2>NOTES FOR C</h2>
<p>Even though the <i>attribute_val</i> argument is declared as <i>void *</i> , it is really the address of a void pointer (i.e., a <i>void **</i> ). Using a <i>void *</i> , however, is more in keeping with C idiom and allows the pointer to be passed without additional casts.</p>
 <h2>NOTES FOR FORTRAN</h2>
<p>All MPI routines in Fortran (except for <i>MPI_WTIME</i> and <i>MPI_WTICK</i> ) have an additional argument <i>ierr</i> at the end of the argument list. <i>ierr</i> is an integer and has the same meaning as the return value of the routine in C. In Fortran, MPI routines are subroutines, and are invoked with the <i>call</i> statement.</p>
<p>All MPI objects (e.g., <i>MPI_Datatype</i> , <i>MPI_Comm</i> ) are of type <i>INTEGER</i> in Fortran. The <i>attribute_val</i> in Fortran is a pointer to a Fortran integer, not a pointer to a <i>void *</i> .</p>

 <h2>ERRORS</h2>
<p>All MPI routines (except <i>MPI_Wtime</i> and <i>MPI_Wtick</i> ) return an error value; C routines as the value of the function and Fortran routines in the last argument. Before the value is returned, the current MPI error handler is called. By default, this error handler aborts the MPI job. The error handler may be changed with <i>MPI_Comm_set_errhandler</i> (for communicators), <i>MPI_File_set_errhandler</i> (for files), and <i>MPI_Win_set_errhandler</i> (for RMA windows). The MPI-1 routine <i>MPI_Errhandler_set</i> may be used but its use is deprecated. The predefined error handler <i>MPI_ERRORS_RETURN</i> may be used to cause error values to be returned. Note that MPI does <b>not</b> guarantee that an MPI program can continue past an error; however, MPI implementations will attempt to continue whenever possible.</p>

<dl> 
<dt><b>MPI_SUCCESS</b></dt> 
<dd>- No error; MPI routine completed successfully.</dd> 
<dt><b>MPI_ERR_ARG</b></dt> 
<dd>- Invalid argument. Some argument is invalid and is not identified by a specific error class (e.g., <i>MPI_ERR_RANK</i> ).</dd> 
<dt><b>MPI_ERR_KEYVAL</b></dt> 
<dd>- Invalid keyval</dd> 
<dt><b>MPI_ERR_WIN</b></dt> 
<dd>- Invalid MPI window object</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl>
