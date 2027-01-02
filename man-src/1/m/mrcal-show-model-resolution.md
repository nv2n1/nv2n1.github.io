---
title: "mrcal-show-model-resolution(1)"
name: "mrcal-show-model-resolution"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mrcal-show-model-resolution/"
description: "mrcal-show-model-resolution – Display the imager resolution for a given model"
---

<p>mrcal-show-model-resolution – Display the imager resolution for a given model</p> <h2>SYNOPSIS</h2>
<pre><code>  $ mrcal-show-model-resolution camera.cameramodel
  ... a plot pops up showing the resolution of the imager in degrees/pixel</code></pre><h2>DESCRIPTION</h2>
<p>The angular resolution of an image varies dramatically from lens to lens and also over the image. This tool visualizes this behavior.</p> <h2>OPTIONS</h2> <h3>POSITIONAL ARGUMENTS</h3>
<pre>  model                 The model to visualize
</pre> <h3>OPTIONAL ARGUMENTS</h3>
<pre>  -h, --help            show this help message and exit
  --gridn GRIDN GRIDN   How densely we should sample the imager. By default we
                        use a 60x40 grid
  --cbmin CBMIN         Minimum range of the colorbar. Autoscaling by default
  --cbmax CBMAX         Maximum range of the colorbar. Autoscaling by default
  --mode {min,max,mean,eccentricity}
                        The resolution varies in different observation
                        directions. This selects the min or max or mean
                        resolution. &quot;eccentricity&quot; reports max/min. The
                        default is &quot;mean&quot;
  --title TITLE         Title string for the plot
  --hardcopy HARDCOPY   Write the output to disk, instead of making an
                        interactive plot
  --terminal TERMINAL   gnuplotlib terminal. The default is good almost
                        always, so most people don't need this option
  --set SET             Extra 'set' directives to gnuplotlib. Can be given
                        multiple times
  --unset UNSET         Extra 'unset' directives to gnuplotlib. Can be given
                        multiple times
</pre> <h2>REPOSITORY</h2>
<p>&lt;https://www.github.com/dkogan/mrcal&gt;</p> <h2>AUTHOR</h2>
<p>Dima Kogan, &quot;&lt;dima@secretsauce.net&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2017-2023 California Institute of Technology (&quot;Caltech&quot;). U.S. Government sponsorship acknowledged. All rights reserved.</p>
<p>Licensed under the Apache License, Version 2.0 (the &quot;License&quot;); You may obtain a copy of the License at</p>

<pre>    http://www.apache.org/licenses/LICENSE-2.0
</pre>
