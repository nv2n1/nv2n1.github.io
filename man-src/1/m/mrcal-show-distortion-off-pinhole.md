---
title: "mrcal-show-distortion-off-pinhole(1)"
name: "mrcal-show-distortion-off-pinhole"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mrcal-show-distortion-off-pinhole/"
description: "mrcal-show-distortion-off-pinhole – Visualize the behavior or a lens model"
---

<p>mrcal-show-distortion-off-pinhole – Visualize the behavior or a lens model</p> <h2>SYNOPSIS</h2>
<pre><code>  $ mrcal-show-distortion-off-pinhole --vectorfield left.cameramodel
  ... a plot pops up showing the vector field of the difference from a pinhole
  projection</code></pre><h2>DESCRIPTION</h2>
<p>This tool is used to examine how a lens model behaves. Depending on the model, the vectors could be very large or very small, and we can scale them by passing '--vectorscale s'. By default we sample in a 60x40 grid, but this spacing can be controlled by passing '--gridn w h'.</p>
<p>By default we render a heat map of the lens effects. We can also see the vectorfield by passing in --vectorfield. Or we can see the radial distortion curve by passing --radial</p>
<p>This tool treats a pinhole projection as a baseline, and visualizes deviations from this baseline. So wide lenses will have a lot of reported &quot;distortion&quot;. Thus pinhole models aren't a good baseline, but pretty much every non-mrcal tool in common use treats lenses as pinhole+distortion, and that makes this visualization useful.</p>
<p>The plots produced with --radial show the magnitude of the radial distortion as a function of the distance to the center. For opencv models the radial distortion is plotted directly from the projection equations: these represent radial distortion explicitly. For other models, we empirically sample the imager from the optical center given by intrinsics[2:4] to the 4 corners and the 4 centers of the imager edges. Note that the splined models often shift the projection center from intrinsics[2:4], causing unnatural-looking curves near the center. This isn't a a bug: intrinsics[2:4] isn't really in the center, which isn't a problem for anything except this visualization.</p> <h2>OPTIONS</h2> <h3>POSITIONAL ARGUMENTS</h3>
<pre>  model                 Input camera model. If &quot;-' is given, we read standard
                        input
</pre> <h3>OPTIONAL ARGUMENTS</h3>
<pre>  -h, --help            show this help message and exit
  --gridn GRIDN GRIDN   How densely we should sample the imager. By default we
                        report a 60x40 grid
  --vectorscale VECTORSCALE
                        Scale the vectors by this factor. Default is 1.0
                        (report the truth), but this is often too small to see
  --radial              Show the radial distortion scale factor instead of a
                        colormap/vectorfield
  --vectorfield         Plot the diff as a vector field instead of as a heat
                        map. The vector field contains more information
                        (magnitude AND direction), but is less clear at a
                        glance
  --show-fisheye-projections
                        Applies to radial plots only. if given, the radial
                        plots include the behavior of common fisheye
                        projections, in addition to the behavior of THIS lens
  --cbmax CBMAX         Maximum range of the colorbar
  --title TITLE         Title string for the plot. Overrides the default
                        title. Exclusive with --extratitle
  --extratitle EXTRATITLE
                        Additional string for the plot to append to the
                        default title. Exclusive with --title
  --hardcopy HARDCOPY   Write the output to disk, instead of making an
                        interactive plot
  --terminal TERMINAL   gnuplotlib terminal. The default is good almost
                        always, so most people don't need this option
  --set SET             Extra 'set' directives to pass to gnuplotlib. May be
                        given multiple times
  --unset UNSET         Extra 'unset' directives to pass to gnuplotlib. May be
                        given multiple times
</pre> <h2>REPOSITORY</h2>
<p>&lt;https://www.github.com/dkogan/mrcal&gt;</p> <h2>AUTHOR</h2>
<p>Dima Kogan, &quot;&lt;dima@secretsauce.net&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2017-2023 California Institute of Technology (&quot;Caltech&quot;). U.S. Government sponsorship acknowledged. All rights reserved.</p>
<p>Licensed under the Apache License, Version 2.0 (the &quot;License&quot;); You may obtain a copy of the License at</p>

<pre>    http://www.apache.org/licenses/LICENSE-2.0
</pre>
