---
title: "MPI_Aint_diff(3)"
name: "mpi_aint_diff"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_aint_diff/"
description: "MPI_Aint_diff – Returns the difference between addr1 and addr2"
---

<p>MPI_Aint_diff – Returns the difference between addr1 and addr2</p> <h2>SYNOPSIS</h2>
<pre><code>
MPI_Aint MPI_Aint_diff(MPI_Aint addr1, MPI_Aint addr2)</code></pre><h2>INPUT PARAMETERS</h2>
<dl> 
<dt><b>addr1</b></dt> 
<dd>- minuend address (integer)</dd> 
<dt><b>addr2</b></dt> 
<dd>- subtrahend address (integer)  </dd>
</dl> <h2>NOTES</h2>
<p>MPI_Aint_diff produces a new MPI_Aint value that is equivalent to the difference between addr1 and addr2 arguments, where addr1 and addr2 represent addresses returned by calls to MPI_GET_ADDRESS. The resulting address is valid only at the process that generated addr1 and addr2, and addr1 and addr2 must correspond to locations in the same object in the same process. The difference is calculated in a manner that results the signed difference from addr1 to addr2, as if the process that originally produced the addresses had called</p>
<pre>(char *) addr1 - (char *) addr2</pre>
<p>on the addresses initially passed to MPI_GET_ADDRESS.</p>
 <h2>SEE ALSO</h2>
<p>MPI_Aint_add</p>
