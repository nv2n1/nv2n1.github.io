---
title: "mDAGFiles(1)"
name: "mdagfiles"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdagfiles/"
description: "mDAGFiles – generate a zip archive containing input files for Pegasus"
---

<p>mDAGFiles – generate a zip archive containing input files for Pegasus</p>
 <h2>SYNOPSIS</h2>
<pre><code>mDAGFiles survey object|location width height band suffix zipfile contact</code></pre><h2>DESCRIPTION</h2>
<p>Connect to a remote service to generate a zip archive containing all of the input files needed by Pegasus to schedule the Montage workflow on the Grid. The zip archive includes the abstract workflow, the output mosaic template header file, and the image tables for the raw images, projected images, and background rectified images.</p>
 <h2>BUGS</h2>
<p>This module have been used extensively but have not been subject to the same rigorous testing to which the core modules have been subjected. We advise users to contact Montage (montage@ipac.caltech.edu) before employing them to verify limitations in their use and changes in the interfaces.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2014 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>
