---
title: "MPI_Type_struct(3)"
name: "mpi_type_struct"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_type_struct/"
description: "MPI_Type_struct – Creates a struct datatype"
---

<p>MPI_Type_struct – Creates a struct datatype</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Type_struct(int count, int array_of_blocklengths[],
MPI_Aint array_of_displacements[],
MPI_Datatype array_of_types[], MPI_Datatype *newtype)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>count</b></dt> 
<dd>- number of blocks also number of entries in arrays array_of_types, array_of_displacements, and array_of_blocklengths (non-negative integer)</dd> 
<dt><b>array_of_blocklengths</b></dt> 
<dd>- number of elements in each block (non-negative integer)</dd> 
<dt><b>array_of_displacements</b></dt> 
<dd>- byte displacement of each block (integer)</dd> 
<dt><b>array_of_types</b></dt> 
<dd>- types of elements in each block (handle)  </dd>
</dl> <h2>OUTPUT PARAMETERS</h2>
<dl> 
<dt><b>newtype</b></dt> 
<dd>- new datatype (handle)  </dd>
</dl> <h2>NOTES</h2>
<p>If an upperbound is set explicitly by using the MPI datatype <i>MPI_UB</i> , the corresponding index must be positive.</p>
<p>The MPI standard originally made vague statements about padding and alignment; this was intended to allow the simple definition of structures that could be sent with a count greater than one. For example,</p>
<pre>struct { int a; char b; } foo;</pre>
<p>may have <i>sizeof(foo) &gt; sizeof(int) + sizeof(char)</i> ; for example, <i>sizeof(foo) == 2*sizeof(int)</i> . The initial version of the MPI standard defined the extent of a datatype as including an <b>epsilon</b> that would have allowed an implementation to make the extent an MPI datatype for this structure equal to <i>2*sizeof(int)</i> .</p>
<p>However, since different systems might define different paddings, there was much discussion by the MPI Forum about what was the correct value of epsilon, and one suggestion was to define epsilon as zero. This would have been the best thing to do in MPI 1.0, particularly since the <i>MPI_UB</i> type allows the user to easily set the end of the structure. Unfortunately, this change did not make it into the final document. Currently, this routine does not add any padding, since the amount of padding needed is determined by the compiler that the user is using to build their code, not the compiler used to construct the MPI library. A later version of MPICH may provide for some natural choices of padding (e.g., multiple of the size of the largest basic member), but users are advised to never depend on this, even with vendor MPI implementations. Instead, if you define a structure datatype and wish to send or receive multiple items, you should explicitly include an <i>MPI_UB</i> entry as the last member of the structure. For example, the following code can be used for the structure foo</p>
<pre>blen[0] = 1; array_of_displacements[0] = 0; oldtypes[0] = MPI_INT;
blen[1] = 1; array_of_displacements[1] = &amp;foo.b - &amp;foo; oldtypes[1] = MPI_CHAR;
blen[2] = 1; array_of_displacements[2] = sizeof(foo); oldtypes[2] = MPI_UB;
MPI_Type_struct(3, blen, array_of_displacements, oldtypes, &amp;newtype);</pre>

 <h2>REMOVED FUNCTION</h2>
<p>The current MPI standard defines this routine as removed. The user should use the replacement routine. The replacement for this routine is <i>MPI_Type_create_struct</i> .</p>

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
<dt><b>MPI_ERR_COUNT</b></dt> 
<dd>- Invalid count argument. Count arguments must be non-negative; a count of zero is often valid.</dd> 
<dt><b>MPI_ERR_TYPE</b></dt> 
<dd>- Invalid datatype argument. Additionally, this error can occur if an uncommitted MPI_Datatype (see <i>MPI_Type_commit</i> ) is used in a communication call.</dd> 
<dt><b>MPI_ERR_OTHER</b></dt> 
<dd>- Other error; use <i>MPI_Error_string</i> to get more information about this error code.  </dd>
</dl>
