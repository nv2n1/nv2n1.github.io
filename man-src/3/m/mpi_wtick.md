---
title: "MPI_Wtick(3)"
name: "mpi_wtick"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mpi_wtick/"
description: "MPI_Wtick – Returns the resolution of MPI_Wtime"
---

<p>MPI_Wtick – Returns the resolution of MPI_Wtime</p> <h2>SYNOPSIS</h2>
<pre><code>
double MPI_Wtick(void)</code></pre><h2>RETURN VALUE</h2>
<p>Time in seconds since an arbitrary time in the past.</p>
 <h2>NOTES</h2>
<p>This is intended to be a high-resolution, elapsed (or wall) clock. See <i>MPI_WTICK</i> to determine the resolution of <i>MPI_WTIME</i> .</p>
<p>If the attribute <i>MPI_WTIME_IS_GLOBAL</i> is defined and true, then the value is synchronized across all processes in <i>MPI_COMM_WORLD</i> .</p>

 <h2>NOTES FOR FORTRAN</h2>
<p>This is a function, declared as <i>DOUBLE PRECISION MPI_WTIME()</i> in Fortran.</p>
 <h2>SEE ALSO</h2>
<p>MPI_Wtick, MPI_Comm_get_attr, MPI_Attr_get</p>
