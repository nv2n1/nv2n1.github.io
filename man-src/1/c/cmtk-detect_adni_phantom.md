---
title: "cmtk-detect_adni_phantom(1)"
name: "cmtk-detect_adni_phantom"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-detect_adni_phantom/"
description: "detect_adni_phantom – Detect ADNI phantom landmarks in phantom image"
---

<p>detect_adni_phantom – Detect ADNI phantom landmarks in phantom image</p> <h2>SYNOPSIS</h2>
<pre><code>detect_adni_phantom InputImage OutputXML</code></pre><h2>DESCRIPTION</h2>
<p>This tool detects the locations of all spherical landmarks in a 3D image of the Magphan EMR051 structural imaging phantom (a.k.a. ADNI Phantom).</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
<dl> 
<dt><b>--help</b></dt> 
<dd>Write list of basic command line options to standard output.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Write complete list of basic and advanced command line options to standard output.</dd> 
<dt><b>--wiki</b></dt> 
<dd>Write list of command line options to standard output in MediaWiki markup.</dd> 
<dt><b>--man</b></dt> 
<dd>Write man page source in 'nroff' markup to standard output.</dd> 
<dt><b>--version</b></dt> 
<dd>Write toolkit version to standard output.</dd> 
<dt><b>--echo</b></dt> 
<dd>Write the current command line to standard output.</dd> 
<dt><b>--verbose-level</b> <i>&lt;integer&gt;</i></dt> 
<dd>Set verbosity level.</dd> 
<dt><b>--verbose</b>, <b>-v</b></dt> 
<dd>Increment verbosity level by 1 (deprecated; supported for backward compatibility).</dd> 
<dt><b>--threads</b> <i>&lt;integer&gt;</i></dt> 
<dd>Set maximum number of parallel threads (for POSIX threads and OpenMP).</dd>
</dl> <h3>Phantom Detection Options</h3>
<dl> 
<dt><b>--tolerant</b></dt> 
<dd>Be tolerant of issues such as partially truncated marker spheres. This should be used with caution only when necessary, and both the phantom image and detection results should be carefully inspected to identify the source of detection problems and verify reliable results.</dd> 
<dt><b>--any-orientation</b></dt> 
<dd>Do not assume standard orientation of the phantom, i.e., allow phantoms scanned upside-down. This makes detection of defective phantoms less robust.</dd> 
<dt><b>--fallback-cnr-centroid</b></dt> 
<dd>Force a fallback to use centroid of CNR spheres rather than center of SNR sphere for initial orientation. This can be used when, for example, the SNR sphere has broken off but is positioned in a way that does not trigger the automatic fallback.</dd> 
<dt><b>--erode-snr</b> <i>&lt;double&gt;</i></dt> 
<dd>Erode SNR sphere by this distance prior to computing SNR estimate. <b>[Default: 10]</b></dd> 
<dt><b>--erode-cnr</b> <i>&lt;double&gt;</i></dt> 
<dd>Erode each CNR sphere by this distance prior to computing CNR estimate. <b>[Default: 5]</b></dd> 
<dt><b>--refine-xform</b></dt> 
<dd>Refine estimated affine transformation after each new landmark is added.</dd> 
<dt><b>--refine-outliers</b></dt> 
<dd>Refine outlier landmarks based on estimated transformation after first sphere detection pass.</dd> 
<dt><b>--exclude-outliers</b></dt> 
<dd>Exclude outlier landmarks before fitting final transformations.</dd> 
<dt><b>--no-bias-correct-spheres</b></dt> 
<dd>Disable intensity bias field correction for each detected sphere. This will likely reduce accuracy of SNR/CNR estimates and also affect localication accuracy of smaller spheres, but may be helpful in extreme cases where bias correction fails completely.</dd>
</dl> <h3>Output Options</h3>
<dl> 
<dt><b>--write-labels</b> <i>&lt;image-path&gt;</i></dt> 
<dd>Output label image path. This image contains the mask of detected spheres, each labeled uniquely in their order in CMTK's ADNI phantom fiducial table. <b>[Default: NONE]</b></dd> 
<dt><b>--write-rigid</b> <i>&lt;transformation-path&gt;</i></dt> 
<dd>Output path for the fitted rigid transformation from phantom space into RAS image standard space. This transformation defines where each sphere should be in the image. <b>[Default: NONE]</b></dd> 
<dt><b>--write-affine</b> <i>&lt;transformation-path&gt;</i></dt> 
<dd>Output path for the fitted affine transformation from phantom space into RAS image standard space. This is the closest linear-fit transformation, and as such it includes scale and shear components not present in the fitted rigid transformations. Since these components are due to scanner miscalibration and distortion, this transformation DOES NOT specify the correct spehre locations in the image, but rather, allows for quantification of scale miscalibration. <b>[Default: NONE]</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
