---
title: "MPI_Session_fromint(3)"
name: "mpi_session_fromint"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_session_fromint/"
description: "MPI_Session_fromint – converts an integer handle to MPI_Session"
---

<p>MPI_Session_fromint – converts an integer handle to MPI_Session</p> <h2>SYNOPSIS</h2>
<pre><code>
MPI_Session MPI_Session_fromint(int session)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>session</b></dt> 
<dd>- session (integer)  </dd>
</dl> <h2>THREAD AND INTERRUPT SAFETY</h2>
<p>This routine is thread-safe. This means that this routine may be safely used by multiple threads without the need for any user-provided thread locks. However, the routine is not interrupt safe. Typically, this is due to the use of memory allocation routines such as <i>malloc</i> or other non-MPICH runtime routines that are themselves not interrupt-safe.</p>
