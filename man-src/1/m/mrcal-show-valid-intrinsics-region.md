---
title: "mrcal-show-valid-intrinsics-region(1)"
name: "mrcal-show-valid-intrinsics-region"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mrcal-show-valid-intrinsics-region/"
description: "mrcal-show-valid-intrinsics-region – Visualize the valid-intrinsics region"
---

<p>mrcal-show-valid-intrinsics-region – Visualize the valid-intrinsics region</p> <h2>SYNOPSIS</h2>
<pre><code>  $ mrcal-show-valid-intrinsics-region --write-image --image image.png left.cameramodel
  Wrote image-valid-intrinsics-region.png</code></pre><h2>DESCRIPTION</h2>
<p>Given a camera model (or models), this tool displays the valid-intrinsics region(s). All the given models MUST contain a valid-intrinsics region. Empty regions are handled properly.</p>
<p>If an image is given, the region is rendered overlaid onto the image.</p>
<p>If --points then we also read x,y points from STDIN, and plot those too.</p>
<p>By default, we use gnuplotlib to make an interactive plot. Alternately, pass --write-image to annotate a given image, and write the new image on disk.</p>
<p>--write-image is not supported together with --points.</p> <h2>OPTIONS</h2> <h3>POSITIONAL ARGUMENTS</h3>
<pre>  models               Input camera model(s)
</pre> <h3>OPTIONAL ARGUMENTS</h3>
<pre>  -h, --help           show this help message and exit
  --write-image        By default I make a plot. If --write-image is given, I
                       output an annotated image instead. The image to
                       annotate is then required, and is given in --image
  --force, -f          With --write-image we refuse to overwrite any existing
                       images. Pass --force to allow overwriting
  --points             If given, I read a set of xy points from STDIN, and
                       include them in the plot. This applies ONLY if not
                       --write-image
  --title TITLE        Extra title string for the plot
  --hardcopy HARDCOPY  Write the output to disk, instead of making an
                       interactive plot
  --terminal TERMINAL  gnuplotlib terminal. The default is good almost always,
                       so most people don't need this option
  --set SET            Extra 'set' directives to gnuplotlib. Can be given
                       multiple times
  --unset UNSET        Extra 'unset' directives to gnuplotlib. Can be given
                       multiple times
  --image IMAGE        Image to annotate. Used both with and without --write-
                       image
</pre> <h2>REPOSITORY</h2>
<p>&lt;https://www.github.com/dkogan/mrcal&gt;</p> <h2>AUTHOR</h2>
<p>Dima Kogan, &quot;&lt;dima@secretsauce.net&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2017-2023 California Institute of Technology (&quot;Caltech&quot;). U.S. Government sponsorship acknowledged. All rights reserved.</p>
<p>Licensed under the Apache License, Version 2.0 (the &quot;License&quot;); You may obtain a copy of the License at</p>

<pre>    http://www.apache.org/licenses/LICENSE-2.0
</pre>
