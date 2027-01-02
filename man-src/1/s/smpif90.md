---
title: "smpif90(1)"
name: "smpif90"
section: "1"
letter: "s"
url: "/docs/linux/man/1-smpif90/"
description: "smpif90 – SMPI Fortran 90 wrapper compiler"
---

<p>smpif90 – SMPI Fortran 90 wrapper compiler</p> <h2>SYNOPSIS</h2>
<pre><code>smpif90 …</code></pre><h2>DESCRIPTION</h2>
<p>smpif90 is a wrapper around the Fortran 90 compiler defined when building SimGrid, adding the right flags in order to use the SimGrid library and SMPI, the MPI implementation within it. Most of the arguments filled to smpif90 will be passed to the underlying compiler directly, except for <b>--version</b> which gives the SimGrid library version, and <b>--compiler-version</b> which gives the F90 compiler version. Please refer to the latter documentation in case of trouble.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>All environment variables taken into account by the underlying compiler will be used by it, but note that the compiler can not be modified.</p> <h2>AUTHORS</h2>
<p>The SimGrid team</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (c) 2014-2025. The SimGrid Team. All rights reserved.</p>
<p>This program is free software; you may redistribute it and/or modify it under the terms of GNU LGPL (v2.1) license.</p> <h2>SEE ALSO</h2>
<p><b>smpirun</b>(1), <b>smpicc</b>(1), <b>smpicxx</b>(1), <b>smpiff</b>(1)</p>
