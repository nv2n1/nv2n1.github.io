---
title: "MPI_Type_f2c(3)"
name: "mpi_type_f2c"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_type_f2c/"
description: "MPI_Type_f2c – converts Fortran INTEGER to MPI_Type"
---

<p>MPI_Type_f2c – converts Fortran INTEGER to MPI_Type</p> <h2>SYNOPSIS</h2>
<pre><code>
MPI_Datatype MPI_Type_f2c(MPI_Fint datatype)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>datatype</b></dt> 
<dd>- datatype (None)  </dd>
</dl> <h2>THREAD AND INTERRUPT SAFETY</h2>
<p>This routine is thread-safe. This means that this routine may be safely used by multiple threads without the need for any user-provided thread locks. However, the routine is not interrupt safe. Typically, this is due to the use of memory allocation routines such as <i>malloc</i> or other non-MPICH runtime routines that are themselves not interrupt-safe.</p>
