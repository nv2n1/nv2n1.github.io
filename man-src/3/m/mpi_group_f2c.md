---
title: "MPI_Group_f2c(3)"
name: "mpi_group_f2c"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_group_f2c/"
description: "MPI_Group_f2c – converts Fortran INTEGER to MPI_Group"
---

<p>MPI_Group_f2c – converts Fortran INTEGER to MPI_Group</p> <h2>SYNOPSIS</h2>
<pre><code>
MPI_Group MPI_Group_f2c(MPI_Fint group)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>group</b></dt> 
<dd>- group (None)  </dd>
</dl> <h2>THREAD AND INTERRUPT SAFETY</h2>
<p>This routine is thread-safe. This means that this routine may be safely used by multiple threads without the need for any user-provided thread locks. However, the routine is not interrupt safe. Typically, this is due to the use of memory allocation routines such as <i>malloc</i> or other non-MPICH runtime routines that are themselves not interrupt-safe.</p>
