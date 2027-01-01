---
title: "MPI_Group_toint(3)"
name: "mpi_group_toint"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_group_toint/"
description: "MPI_Group_toint – converts MPI_Group to an integer handle"
---

<p>MPI_Group_toint – converts MPI_Group to an integer handle</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Group_toint(MPI_Group group)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>group</b></dt> 
<dd>- group (handle)  </dd>
</dl> <h2>THREAD AND INTERRUPT SAFETY</h2>
<p>This routine is thread-safe. This means that this routine may be safely used by multiple threads without the need for any user-provided thread locks. However, the routine is not interrupt safe. Typically, this is due to the use of memory allocation routines such as <i>malloc</i> or other non-MPICH runtime routines that are themselves not interrupt-safe.</p>
