---
title: "MPI_Aint_add(3)"
name: "mpi_aint_add"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_aint_add/"
description: "MPI_Aint_add – Returns the sum of base and disp"
---

<p>MPI_Aint_add – Returns the sum of base and disp</p> <h2>SYNOPSIS</h2>
<pre><code>
MPI_Aint MPI_Aint_add(MPI_Aint base, MPI_Aint disp)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>base</b></dt> 
<dd>- base address (integer)</dd> 
<dt><b>disp</b></dt> 
<dd>- displacement (integer)  </dd>
</dl> <h2>NOTES</h2>
<p>MPI_Aint_Add produces a new MPI_Aint value that is equivalent to the sum of the base and disp arguments, where base represents a base address returned by a call to MPI_GET_ADDRESS and disp represents a signed integer displacement. The resulting address is valid only at the process that generated base, and it must correspond to a location in the same object referenced by base. The addition is performed in a manner that results in the correct MPI_Aint representation of the output address, as if the process that originally produced base had called</p>
<pre>MPI_Get_address((char *) base + disp, &amp;result)</pre>

 <h2>SEE ALSO</h2>
<p>MPI_Aint_diff</p>
