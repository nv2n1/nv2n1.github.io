---
title: "mrcal-from-cahvor(1)"
name: "mrcal-from-cahvor"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mrcal-from-cahvor/"
description: "mrcal-from-cahvor – Converts a .cahvor-formatted camera model to the .cameramodel file format"
---

<p>mrcal-from-cahvor – Converts a .cahvor-formatted camera model to the .cameramodel file format</p> <h2>SYNOPSIS</h2>
<pre><code>  $ mrcal-from-cahvor model1.cahvor model2.cahvor
  Wrote model1.cameramodel
  Wrote model2.cameramodel</code></pre><h2>DESCRIPTION</h2>
<p>File formats supported by mrcal are described at &lt;https://mrcal.secretsauce.net/cameramodels.html#cameramodel-file-formats&gt;</p>
<p>This tool converts the given model(s) to the cameramodel file format. No changes to the content are made; this is purely a format converter (the mrcal-convert-lensmodel tool fits different lens models instead). Model filenames are given on the commandline. Output is written to the same directory, with the same filename, but with a .cameramodel extension.</p>
<p>If the model is omitted or given as &quot;-&quot;, the input is read from standard input, and the output is written to standard output</p> <h2>OPTIONS</h2> <h3>POSITIONAL ARGUMENTS</h3>
<pre>  model            Input camera model
</pre> <h3>OPTIONAL ARGUMENTS</h3>
<pre>  -h, --help       show this help message and exit
  --force, -f      By default existing files are not overwritten. Pass --force
                   to overwrite them without complaint
  --outdir OUTDIR  Directory to write the output models into. If omitted, we
                   write the output models to the same directory as the input
                   models
</pre> <h2>REPOSITORY</h2>
<p>&lt;https://www.github.com/dkogan/mrcal&gt;</p> <h2>AUTHOR</h2>
<p>Dima Kogan, &quot;&lt;dima@secretsauce.net&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2017-2023 California Institute of Technology (&quot;Caltech&quot;). U.S. Government sponsorship acknowledged. All rights reserved.</p>
<p>Licensed under the Apache License, Version 2.0 (the &quot;License&quot;); You may obtain a copy of the License at</p>

<pre>    http://www.apache.org/licenses/LICENSE-2.0
</pre>
