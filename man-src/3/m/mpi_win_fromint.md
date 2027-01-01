---
title: "MPI_Win_fromint(3)"
name: "mpi_win_fromint"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_win_fromint/"
description: "MPI_Win_fromint – converts an integer handle to MPI_Win"
---

<p>MPI_Win_fromint – converts an integer handle to MPI_Win</p> <h2>SYNOPSIS</h2>
<pre><code>
MPI_Win MPI_Win_fromint(int win)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>win</b></dt> 
<dd>- win (integer)  </dd>
</dl> <h2>THREAD AND INTERRUPT SAFETY</h2>
<p>This routine is thread-safe. This means that this routine may be safely used by multiple threads without the need for any user-provided thread locks. However, the routine is not interrupt safe. Typically, this is due to the use of memory allocation routines such as <i>malloc</i> or other non-MPICH runtime routines that are themselves not interrupt-safe.</p>
