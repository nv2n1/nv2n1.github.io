---
title: "MPIX_Query_hip_support(3)"
name: "mpix_query_hip_support"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpix_query_hip_support/"
description: "MPIX_Query_hip_support – Returns whether HIP (AMD GPU) is supported"
---

<p>MPIX_Query_hip_support – Returns whether HIP (AMD GPU) is supported</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPIX_Query_hip_support(void)</code></pre><h2>THREAD AND INTERRUPT SAFETY</h2>
<p>This routine is thread-safe. This means that this routine may be safely used by multiple threads without the need for any user-provided thread locks. However, the routine is not interrupt safe. Typically, this is due to the use of memory allocation routines such as <i>malloc</i> or other non-MPICH runtime routines that are themselves not interrupt-safe.</p>
 <h2>NOTES FOR FORTRAN</h2>
<p>All MPI routines in Fortran (except for <i>MPI_WTIME</i> and <i>MPI_WTICK</i> ) have an additional argument <i>ierr</i> at the end of the argument list. <i>ierr</i> is an integer and has the same meaning as the return value of the routine in C. In Fortran, MPI routines are subroutines, and are invoked with the <i>call</i> statement.</p>
<p>All MPI objects (e.g., <i>MPI_Datatype</i> , <i>MPI_Comm</i> ) are of type <i>INTEGER</i> in Fortran.</p>
