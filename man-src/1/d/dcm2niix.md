---
title: "dcm2niix(1)"
name: "dcm2niix"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dcm2niix/"
description: "dcm2niix – DICOM to NifTI converter"
---

<p>dcm2niix – DICOM to NifTI converter</p> <h2>SYNOPSIS</h2>
<pre><code>dcm2niix [options] &lt;sourcedir&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Most medical imaging devices save images in some variation of the popular DICOM format. However, most scientific tools expect medical images to be stored in the comparatively simpler NIfTI format. <b>dcm2niix</b> is designed to perform such conversion from DICOM to NIfTI with a simple command-line interface.</p>
<p>Please be advised that <b>dcm2niix</b> has been developed for research purposes only and should not be considered a clinical tool.</p> <h2>OPTIONS</h2>
<p>-1..-9 gz compression level (1=fastest..9=smallest, default 6)</p> <dl> 
<dt><b>-b</b><i> &lt;y/i/n&gt;</i></dt> 
<dd>Save additional BIDS metadata to a side-car .json file (default y). The &quot;i&quot;nput-only option reads DICOMs but saves neither BIDS nor NIfTI.</dd>
</dl><dl> 
<dt><b>-ba &lt;y/n&gt; anonymize BIDS (default y).</b></dt> 
<dd>If &quot;n&quot;o, side-car may report patient name, age and weight.</dd>
</dl><dl> 
<dt><b>-f</b><i> &lt;format&gt;</i></dt> 
<dd>Format string for the output filename(s). The following specifiers are supported:</dd>
</dl> <ul> <li>%a, antenna (coil) name</li> <li>%b, basename (filename of 1st DICOM file)</li> <li>%c, comments</li> <li>%d, description</li> <li>%e, echo number</li> <li>%f, folder name</li> <li>%i, patient ID</li> <li>%j, series instance UID</li> <li>%k, study instance UID</li> <li>%m, manufacturer</li> <li>%n, patient name</li> <li>%o, media object instance UID</li> <li>%p, protocol</li> <li>%r, instance number (of 1st DICOM file)</li> <li>%s, series number</li> <li>%t, time</li> <li>%u, acquisition number</li> <li>%v, vendor</li> <li>%x, study ID</li> <li>%z, sequence name</li>
</ul>
<p>The default format string is &quot;%p_%e_%4s&quot;.</p>
<dl> 
<dt><b>-g</b><i> &lt;y/n/o/i&gt;</i></dt> 
<dd>Generate defaults file (default n) If &quot;y&quot;, create default file on completion If &quot;n&quot;, default will not be written If &quot;o&quot;, only reset and write defaults If &quot;i&quot;, the values of the defaults file are ignored : reset defaults], default n)</dd> 
<dt><b>-h</b></dt> 
<dd>Show help</dd> 
<dt><b>-i</b><i> &lt;y/n&gt;</i></dt> 
<dd>Ignore derived, localizer and 2D images (default n)</dd> 
<dt><b>-l</b><i> &lt;y/n/o&gt;</i></dt> 
<dd>Losslessly scale 16-bit integers to use maximal dynamic range (default o). If &quot;y&quot;, then intensity rescaled to use full 16-bit range. If &quot;n&quot;, data not scaled uint16 will be saved as int16. If &quot;o&quot;, original data and datatype preserved.</dd> 
<dt><b>-m</b><i> &lt;y/n/2&gt;</i></dt> 
<dd>Merge slices from the same series regardless of study time, echo, coil, orientation, etc. (default 2). If &quot;2&quot;, automatic based on image modality.</dd> 
<dt><b>-n</b><i> &lt;number&gt;</i></dt> 
<dd>Only convert this series CRC number. Provide a negative number for listing of series CRC numbers in input folder.</dd> 
<dt><b>-o</b><i> &lt;path&gt;</i></dt> 
<dd>Output directory where the converted files should be saved. If unspecified, the files are saved within the specified source directory.</dd> 
<dt><b>-p</b><i> &lt;y/n&gt;</i></dt> 
<dd>Use Philips precise float (rather than display) scaling.</dd> 
<dt><b>-r</b><i> &lt;y/n&gt;</i></dt> 
<dd>Rename instead of convert DICOMs. Useful for organizing images.</dd> 
<dt><b>-s</b><i> &lt;y/n&gt;</i></dt> 
<dd>Convert a single file only.</dd> 
<dt><b>-t</b><i> &lt;y/n&gt;</i></dt> 
<dd>Save patient details as text notes.</dd> 
<dt><b>-u</b></dt> 
<dd>Update check: attempts to see if newer version is available.</dd> 
<dt><b>-v</b><i> &lt;2/y/n&gt;</i></dt> 
<dd>Enable verbose output. &quot;n&quot; for succinct, &quot;y&quot; for verbose, &quot;2&quot; for high verbosity</dd> 
<dt><b>-x</b><i> &lt;y/n/i&gt;</i></dt> 
<dd>Crop images. This will attempt to remove excess neck from 3D acquisitions. If &quot;i&quot;, images are neither cropped nor rotated to canonical space.</dd> 
<dt><b>-z</b><i> &lt;y/i/n&gt;</i></dt> 
<dd>Desired compression method. The &quot;y&quot;es option uses the external program pigz if available. The &quot;i&quot; option compresses the image using the slower built-in compression routines.</dd> 
<dt><b>--big-endian</b><i> &lt;y/n/o&gt;</i></dt> 
<dd>Byte order (default o). Optimal is machine native</dd> 
<dt><b>--progress</b></dt> 
<dd>Slicer format progress information (y/n, default n)</dd> 
<dt><b>--ignore_trigger_times</b></dt> 
<dd>Disregard values in 0018,1060 and 0020,9153</dd> 
<dt><b>--terse</b></dt> 
<dd>Omit filename post-fixes (can cause overwrites)</dd> 
<dt><b>--version</b></dt> 
<dd>Report version and terminate</dd> 
<dt><b>--xml</b></dt> 
<dd>Slicer format features</dd>
</dl><h2>LICENSING</h2>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved. This file is offered as-is, without any warranty. The dcm2niix project is distributed under the BSD 2-Clause License.</p> <h2>Author</h2>
<p>This manual was developed by Ghislain Antony Vaillant and is maintained by the community</p> <h2>Copyright</h2>
<p>2021 The dcm2niix contributors</p>
