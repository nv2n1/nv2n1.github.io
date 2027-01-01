---
title: "MPI_Type_toint(3)"
name: "mpi_type_toint"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_type_toint/"
description: "MPI_Type_toint – converts MPI_Type to an integer handle"
---

<p>MPI_Type_toint – converts MPI_Type to an integer handle</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Type_toint(MPI_Datatype datatype)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>datatype</b></dt> 
<dd>- datatype (handle)  </dd>
</dl> <h2>THREAD AND INTERRUPT SAFETY</h2>
<p>This routine is thread-safe. This means that this routine may be safely used by multiple threads without the need for any user-provided thread locks. However, the routine is not interrupt safe. Typically, this is due to the use of memory allocation routines such as <i>malloc</i> or other non-MPICH runtime routines that are themselves not interrupt-safe.</p>
