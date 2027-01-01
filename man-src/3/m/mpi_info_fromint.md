---
title: "MPI_Info_fromint(3)"
name: "mpi_info_fromint"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_info_fromint/"
description: "MPI_Info_fromint – converts an integer handle to MPI_Info"
---

<p>MPI_Info_fromint – converts an integer handle to MPI_Info</p> <h2>SYNOPSIS</h2>
<pre><code>
MPI_Info MPI_Info_fromint(int info)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>info</b></dt> 
<dd>- info (integer)  </dd>
</dl> <h2>THREAD AND INTERRUPT SAFETY</h2>
<p>This routine is thread-safe. This means that this routine may be safely used by multiple threads without the need for any user-provided thread locks. However, the routine is not interrupt safe. Typically, this is due to the use of memory allocation routines such as <i>malloc</i> or other non-MPICH runtime routines that are themselves not interrupt-safe.</p>
