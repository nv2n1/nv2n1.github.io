---
title: "MPI_Op_c2f(3)"
name: "mpi_op_c2f"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_op_c2f/"
description: "MPI_Op_c2f – converts MPI_Op to Fortran INTEGER"
---

<p>MPI_Op_c2f – converts MPI_Op to Fortran INTEGER</p> <h2>SYNOPSIS</h2>
<pre><code>
MPI_Fint MPI_Op_c2f(MPI_Op op)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>op</b></dt> 
<dd>- op (handle)  </dd>
</dl> <h2>THREAD AND INTERRUPT SAFETY</h2>
<p>This routine is thread-safe. This means that this routine may be safely used by multiple threads without the need for any user-provided thread locks. However, the routine is not interrupt safe. Typically, this is due to the use of memory allocation routines such as <i>malloc</i> or other non-MPICH runtime routines that are themselves not interrupt-safe.</p>
