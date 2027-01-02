---
title: "mrcal-is-within-valid-intrinsics-region(1)"
name: "mrcal-is-within-valid-intrinsics-region"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mrcal-is-within-valid-intrinsics-region/"
description: "mrcal-is-within-valid-intrinsics-region – Reports which input points lie within the valid-intrinsics region"
---

<p>mrcal-is-within-valid-intrinsics-region – Reports which input points lie within the valid-intrinsics region</p> <h2>SYNOPSIS</h2>
<pre><code>  $ &lt; points-in.vnl
    mrcal-is-within-valid-intrinsics-region --cols-xy x y
      camera.cameramodel
    &gt; points-annotated.vnl</code></pre><h2>DESCRIPTION</h2>
<p>mrcal camera models may have an estimate of the region of the imager where the intrinsics are trustworthy (originally computed with a low-enough error and uncertainty). When using a model, we may want to process points that fall outside of this region differently from points that fall within this region. This tool augments an incoming vnlog with a new column, indicating whether each point does or does not fall within the region.</p>
<p>The input data comes in on standard input, and the output data is written to standard output. Both are vnlog data: a human-readable table of ascii text. The names of the x and y columns in the input are given in the required --cols-xy argument. The output contains all the columns from the input, with an extra column appended at the end, containing the results. The name of this column can be specified with --col-output, but this can be omitted if the default 'is-within-valid-intrinsics-region' is acceptable.</p> <h2>OPTIONS</h2> <h3>POSITIONAL ARGUMENTS</h3>
<pre>  model                 Camera model
</pre> <h3>OPTIONAL ARGUMENTS</h3>
<pre>  -h, --help            show this help message and exit
  --cols-xy COLS_XY COLS_XY
                        The names of the columns in the input containing the x
                        and y pixel coordinates respectively. This is required
  --col-output COL_OUTPUT
                        The name of the column to append in the output. This
                        is optional; a reasonable default will be used if
                        omitted
</pre> <h2>REPOSITORY</h2>
<p>&lt;https://www.github.com/dkogan/mrcal&gt;</p> <h2>AUTHOR</h2>
<p>Dima Kogan, &quot;&lt;dima@secretsauce.net&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2017-2023 California Institute of Technology (&quot;Caltech&quot;). U.S. Government sponsorship acknowledged. All rights reserved.</p>
<p>Licensed under the Apache License, Version 2.0 (the &quot;License&quot;); You may obtain a copy of the License at</p>

<pre>    http://www.apache.org/licenses/LICENSE-2.0
</pre>
