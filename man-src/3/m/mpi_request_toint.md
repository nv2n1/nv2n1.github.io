---
title: "MPI_Request_toint(3)"
name: "mpi_request_toint"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_request_toint/"
description: "MPI_Request_toint – converts MPI_Request to an integer handle"
---

<p>MPI_Request_toint – converts MPI_Request to an integer handle</p> <h2>SYNOPSIS</h2>
<pre><code>
int MPI_Request_toint(MPI_Request request)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>request</b></dt> 
<dd>- communication request (handle)  </dd>
</dl> <h2>THREAD AND INTERRUPT SAFETY</h2>
<p>This routine is thread-safe. This means that this routine may be safely used by multiple threads without the need for any user-provided thread locks. However, the routine is not interrupt safe. Typically, this is due to the use of memory allocation routines such as <i>malloc</i> or other non-MPICH runtime routines that are themselves not interrupt-safe.</p>
