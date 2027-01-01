---
title: "MPI_Errhandler_fromint(3)"
name: "mpi_errhandler_fromint"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_errhandler_fromint/"
description: "MPI_Errhandler_fromint – converts an integer handle to MPI_Errhandler"
---

<p>MPI_Errhandler_fromint – converts an integer handle to MPI_Errhandler</p> <h2>SYNOPSIS</h2>
<pre><code>
MPI_Errhandler MPI_Errhandler_fromint(int errhandler)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>errhandler</b></dt> 
<dd>- errhandler (integer)  </dd>
</dl> <h2>THREAD AND INTERRUPT SAFETY</h2>
<p>This routine is thread-safe. This means that this routine may be safely used by multiple threads without the need for any user-provided thread locks. However, the routine is not interrupt safe. Typically, this is due to the use of memory allocation routines such as <i>malloc</i> or other non-MPICH runtime routines that are themselves not interrupt-safe.</p>
