---
title: "gyoto-mpi-worker.9(1)"
name: "gyoto-mpi-worker-9"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gyoto-mpi-worker-9/"
description: "Gyoto – the General relativitY Orbit Tracer of Observatoire de Paris"
---

<p>Gyoto – the General relativitY Orbit Tracer of Observatoire de Paris</p> <h2>SYNOPSIS</h2>
<pre><code>gyoto-mpi-worker.SOVERS [MPI options]</code></pre><h2>DESCRIPTION</h2>
<p>Gyoto is a framework for computing geodesics in curved space-times. The <b>gyoto-mpi-worker</b> helper program is not meant to be executed directly by the user. It is spawned by the MPI frawework when using multi-processing. It does not process any command-line parameter, but passes them to <a href="/docs/linux/man/3-mpi_init/">MPI_Init</a>(3). <b>gyoto-mpi-worker</b> is bound to a specific version of the Gyoto application binary interface (ABI). To allow for co-installation of several versions of the Gyoto library, the SO information digits are appended to the executable name.</p> <h2>AUTHOR</h2>
<p>Thibaut Paumard &lt;thibaut.paumard@obspm.fr&gt; wrote this manual.</p> <h2>SEE ALSO</h2>
<p><b>gyoto</b>(1)</p>
