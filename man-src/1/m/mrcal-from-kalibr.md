---
title: "mrcal-from-kalibr(1)"
name: "mrcal-from-kalibr"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mrcal-from-kalibr/"
description: "mrcal-from-kalibr – Converts a kalibr-formatted camera model to the .cameramodel file format"
---

<p>mrcal-from-kalibr – Converts a kalibr-formatted camera model to the .cameramodel file format</p> <h2>SYNOPSIS</h2>
<pre><code>  $ cat model.yaml
  cam0:
    camera_model: pinhole
    intrinsics: [461.629, 460.152, 362.680, 246.049]
    distortion_model: radtan
    distortion_coeffs: [-0.27695497, 0.06712482, 0.00087538, 0.00011556]
    T_cam_imu:
    - [0.01779318, 0.99967549,-0.01822936, 0.07008565]
    - [-0.9998017, 0.01795239, 0.00860714,-0.01771023]
    - [0.00893160, 0.01807260, 0.99979678, 0.00399246]
    - [0.0, 0.0, 0.0, 1.0]
    timeshift_cam_imu: -8.121e-05
    rostopic: /cam0/image_raw
    resolution: [752, 480]
  $ mrcal-from-kalibr model.yaml
  Wrote model-cam0.cameramodel
  $ cat model-cam0.cameramodel
  {
      'lensmodel':  'LENSMODEL_OPENCV4',
      # intrinsics are fx,fy,cx,cy,distortion0,distortion1,....
      'intrinsics': [ 461.629, 460.152, 362.68, 246.049, -0.27695497, 0.06712482, 0.00087538, 0.00011556,],
      'rt_cam_ref': [ 0, 0, 0, 0, 0, 0,],
      'extrinsics': [ 0, 0, 0, 0, 0, 0,], # for compatibility with mrcal &lt; 2.5
      'imagersize': [ 752, 480,],
  }</code></pre><h2>DESCRIPTION</h2>
<p>File formats supported by mrcal are described at &lt;https://mrcal.secretsauce.net/cameramodels.html#cameramodel-file-formats&gt;</p>
<p>This tool converts the given model(s) to the mrcal-native .cameramodel file format. No changes to the content are made; this is purely a format converter (the mrcal-convert-lensmodel tool fits different lens models instead). Model filenames are given on the commandline. Output is written to the same directory, with the same filename, but annotated with the camera name from the data file, and with a .cameramodel extension.</p>
<p>If the model is omitted or given as &quot;-&quot;, the input is read from standard input, and the output is written to standard output</p>
<p>Unlike mrcal .cameramodel files where one camera is described by one file, the .yaml files used by kalibr are intended to describe multiple cameras. This format conversion tool will write out multiple .cameramodel file to represent the given data. To select a single camera, pass --camera CAMERA.</p>
<p>By default we set the extrinsics of camera-0 as they appear in the input: the &quot;previous&quot; camera from camera-0 is used as the reference coordinate system. If we want to force camera-0 to have an identity transform, pass --cam0-at-reference. Usually this will be the case anyway in the input data, but this option makes sure.</p>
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
<pre>  model                Input camera model; '-' to read standard input
</pre> <h3>OPTIONAL ARGUMENTS</h3>
<pre>  -h, --help           show this help message and exit
  --cam0-at-reference  By default we set the extrinsics of camera-0 as they
                       appear in the input. If we want to force camera-0 to
                       have an identity transform, pass --cam0-at-reference.
                       Usually this will be the case anyway in the input data,
                       but this option makes sure
  --camera CAMERA      Kalibr model files may contain multiple cameras,
                       selected by this argument. If omitted, all available
                       cameras will be read. If given, we read JUST the one
                       requested camera
  --force, -f          By default existing files are not overwritten. Pass
                       --force to overwrite them without complaint
  --outdir OUTDIR      Directory to write the output models into. If omitted,
                       we write the output models to the same directory as the
                       input models
</pre> <h2>REPOSITORY</h2>
<p>&lt;https://www.github.com/dkogan/mrcal&gt;</p> <h2>AUTHOR</h2>
<p>Dima Kogan, &quot;&lt;dima@secretsauce.net&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2017-2023 California Institute of Technology (&quot;Caltech&quot;). U.S. Government sponsorship acknowledged. All rights reserved.</p>
<p>Licensed under the Apache License, Version 2.0 (the &quot;License&quot;); You may obtain a copy of the License at</p>

<pre>    http://www.apache.org/licenses/LICENSE-2.0
</pre>
