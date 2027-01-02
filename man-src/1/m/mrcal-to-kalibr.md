---
title: "mrcal-to-kalibr(1)"
name: "mrcal-to-kalibr"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mrcal-to-kalibr/"
description: "mrcal-to-kalibr – Converts cameramodel(s) to the file format used by kalibr"
---

<p>mrcal-to-kalibr – Converts cameramodel(s) to the file format used by kalibr</p> <h2>SYNOPSIS</h2>
<pre><code>  $ mrcal-to-kalibr model1.cameramodel model2.cameramodel &gt; model.yaml
  [model.yaml is now a kalibr model describing the two cameras]</code></pre><h2>DESCRIPTION</h2>
<p>File formats supported by mrcal are described at &lt;https://mrcal.secretsauce.net/cameramodels.html#cameramodel-file-formats&gt;</p>
<p>This tool converts the given model(s) to the .yaml format used by kalibr. No changes to the content are made; this is purely a format converter (the mrcal-convert-lensmodel tool fits different lens models instead).</p>
<p>Unlike mrcal .cameramodel files where one camera is described by one file, the .yaml files used by kalibr are intended to describe multiple cameras. This format conversion tool will write out a single kalibr .yaml model containing ALL the given models. The names of the models in the kalibr data will be &quot;cam0&quot;, &quot;cam1&quot;, ...</p>
<p>Since we always write out one kalibr model and since we don't know what it should be called, the output of this tool always goes to standard output.</p>
<p>If the model is omitted or given as &quot;-&quot;, the input is read from standard input, and only the one input model is processed.</p>
<p>By default we set the extrinsics of camera-0 as they appear in the input: the reference coordinate system is set to the previous&quot; camera from camera-0. If we want to force camera-0 to have an identity transform, pass --cam0-at-reference.</p>
<p>The kalibr format is described at &lt;https://github.com/ethz-asl/kalibr/wiki/Yaml-formats&gt;</p>
<p>At this time we only support</p>

<pre>  - LENSMODEL_PINHOLE
  - LENSMODEL_OPENCV4
  - LENSMODEL_CAHVOR  (experimental)
  - LENSMODEL_CAHVORE (experimental)
</pre>
<p>which corresponds to</p>

<pre>  camera_model == 'pinhole' and distortion_model in ('radtan','none')
</pre> <h2>OPTIONS</h2> <h3>POSITIONAL ARGUMENTS</h3>
<pre>  model                Input camera model
</pre> <h3>OPTIONAL ARGUMENTS</h3>
<pre>  -h, --help           show this help message and exit
  --cam0-at-reference  By default we set the extrinsics of camera-0 as they
                       appear in the input. If we want to force camera-0 to
                       have an identity transform, pass --cam0-at-reference.
                       Usually this will be the case anyway in the input data,
                       but this option makes sure
</pre> <h2>REPOSITORY</h2>
<p>&lt;https://www.github.com/dkogan/mrcal&gt;</p> <h2>AUTHOR</h2>
<p>Dima Kogan, &quot;&lt;dima@secretsauce.net&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2017-2023 California Institute of Technology (&quot;Caltech&quot;). U.S. Government sponsorship acknowledged. All rights reserved.</p>
<p>Licensed under the Apache License, Version 2.0 (the &quot;License&quot;); You may obtain a copy of the License at</p>

<pre>    http://www.apache.org/licenses/LICENSE-2.0
</pre>
