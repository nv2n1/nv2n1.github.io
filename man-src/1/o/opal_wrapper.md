---

title: "opal_wrapper(1)"
name: "opal_wrapper"
section: "1"
letter: "o"
url: "/docs/linux/man/1-opal_wrapper/"
description: "opal_wrapper – Back-end Open MPI wrapper command"
---

<p>opal_wrapper – Back-end Open MPI wrapper command</p> <h2>DESCRIPTION</h2>
<p><b>opal_wrapper</b> is not meant to be called directly by end users. It is automatically invoked as the back-end by the Open MPI wrapper commands such as: <b>mpicc</b>, <b>mpicxx</b>, and <b>mpifort</b> (and its legacy/deprecated aliases <b>mpif77</b> and <b>mpif90</b>).</p>
<p>Some Open MPI installations may have additional wrapper commands, and/or have renamed the wrapper compilers listed above to avoid executable name conflicts with other MPI implementations. Hence, you may also have wrapper compilers installed including the following names: <b>mpifort.openmpi</b> (and the legacy/deprecated aliases <b>mpif90.openmpi</b> and <b>mpif77.openmpi</b>), <b>mpicxx.openmpi</b>, <b>mpicc.openmpi</b>.</p>
<p><b>See also:</b></p> <p>The following may exist depending on your particular Open MPI installation: <a href="/docs/linux/man/1-mpicc/">mpicc</a>(1), <a href="/docs/linux/man/1-mpicxx/">mpicxx</a>(1), <a href="/docs/linux/man/1-mpifort/">mpifort</a>(1)</p><h2>Copyright</h2>
<p>2003-2026, The Open MPI Community</p>
