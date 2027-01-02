---
title: "hdf2jpeg(1)"
name: "hdf2jpeg"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hdf2jpeg/"
description: "hdf2jpeg – convert HDF images to JPEG"
---

<p>hdf2jpeg – convert HDF images to JPEG</p> <h2>SYNOPSIS</h2>
<pre><code>hdf2jpeg hdf-file output-template</code></pre><h2>DESCRIPTION</h2>
<p><b>hdf2jpeg</b> reads images from <i>hdf-file</i> and converts them to JPEG format. <i>output-template</i> is the template for the names of the output files. It may contain the special character &quot;#&quot;, which will be replaced by the reference number of the HDF image being extracted. The default format is &quot;file.#.jpg&quot;.</p> <h2>SEE ALSO</h2>
<p><b>jpeg2hdf</b>(1), <b>hdf</b>(5)</p>
