---
title: "mrcal-reproject-points(1)"
name: "mrcal-reproject-points"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mrcal-reproject-points/"
description: "mrcal-reproject-points – Reprojects pixel observations from one model to another"
---

<p>mrcal-reproject-points – Reprojects pixel observations from one model to another</p> <h2>SYNOPSIS</h2>
<pre><code>  $ &lt; points-in.vnl
    mrcal-reproject-points
      from.cameramodel to.cameramodel
    &gt; points-out.vnl</code></pre><h2>DESCRIPTION</h2>
<p>This tool takes a set of pixel observations of points captured by one camera model, and transforms them into observations of the same points captured by another model. This is similar to mrcal-reproject-image, but acts on discrete points, rather than on whole images. The two sets of intrinsics are always used. The translation component of the extrinsics is always ignored; the rotation is ignored as well if --intrinsics-only.</p>
<p>This allows one to combine multiple image-processing techniques that expect different projections. For instance, planes projected using a pinhole projection have some nice properties, and we can use those after running this tool.</p>
<p>The input data comes in on standard input, and the output data is written to standard output. Both are vnlog data: human-readable text with 2 columns: x and y pixel coords. Comments are allowed, and start with the '#' character.</p> <h2>OPTIONS</h2> <h3>POSITIONAL ARGUMENTS</h3>
<pre>  model-from         Camera model for the input points.
  model-to           Camera model for the output points.
</pre> <h3>OPTIONAL ARGUMENTS</h3>
<pre>  -h, --help         show this help message and exit
  --intrinsics-only  By default, the relative camera rotation is used in the
                     transformation. If we want to use the intrinsics ONLY,
                     pass --intrinsics-only. Note that relative translation is
                     ALWAYS ignored
</pre> <h2>REPOSITORY</h2>
<p>&lt;https://www.github.com/dkogan/mrcal&gt;</p> <h2>AUTHOR</h2>
<p>Dima Kogan, &quot;&lt;dima@secretsauce.net&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2017-2023 California Institute of Technology (&quot;Caltech&quot;). U.S. Government sponsorship acknowledged. All rights reserved.</p>
<p>Licensed under the Apache License, Version 2.0 (the &quot;License&quot;); You may obtain a copy of the License at</p>

<pre>    http://www.apache.org/licenses/LICENSE-2.0
</pre>
