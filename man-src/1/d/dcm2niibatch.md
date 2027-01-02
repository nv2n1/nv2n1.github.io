---
title: "dcm2niibatch(1)"
name: "dcm2niibatch"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dcm2niibatch/"
description: "dcm2niibatch – DICOM to NifTI batch converter"
---

<p>dcm2niibatch – DICOM to NifTI batch converter</p> <h2>SYNOPSIS</h2>
<pre><code>dcm2niixbatch &lt;configuration-file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Most medical imaging devices save images in some variation of the popular DICOM format. However, most scientific tools expect medical images to be stored in the comparatively simpler NIfTI format. <b>dcm2niix</b> is designed to perform such conversion from DICOM to NIfTI with a simple command-line interface.</p>
<p><b>dcm2niibatch</b> acts as a wrapper around <b>dcm2niix</b> and allows the processing of multiple DICOM sequences by specifying the list of files and settings in a yaml text file. The makes processing a dataset of DICOM scans simpler and more easily repeatable.</p>
<p>In addition, yaml files are designed to be both human and machine readable and a script can easily be written in many programming languages to automatically create a yaml file based on an existing folder structure.</p>
<p>Please be advised that <b>dcm2niix</b> and <b>dcm2niibatch</b> have been developed for research purposes only and should not be considered a clinical tool.</p> <h2>CONFIGURATION FILE FORMAT</h2>
<p>Perform a batch conversion of multiple dicoms using <b>dcm2niibatch</b>, which is run by passing a configuration file e.g <i>dcm2niibatch batch_config.yml</i></p>
<p>The configuration file should be in yaml format as shown in example <i>batch_config.yaml</i></p> 
<pre>Options:
  isGz:             false
  isFlipY:          false
  isVerbose:        false
  isCreateBIDS:     false
  isOnlySingleFile: false
Files:
    -
      in_dir:           /path/to/first/folder
      out_dir:          /path/to/output/folder
      filename:         dcemri
    -
      in_dir:           /path/to/second/folder
      out_dir:          /path/to/output/folder
      filename:         fa3
</pre>
<p>You can add as many files as you want to convert as long as this structure stays consistent. Note that a dash must separate each file.</p>
<p>in_dir Path to the dicom files</p>
<p>out_dir Path to save the nifti file</p>
<p>filename File name of nifti file to save</p> <h2>SEE ALSO</h2>
<p><b>dcm2niix(1)</b></p> <h2>LICENSING</h2>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved. This file is offered as-is, without any warranty.</p> <h2>Author</h2>
<p>This manual was developed and is maintained by Benjamin Irving &lt;mail@birving.com&gt;</p> <h2>Copyright</h2>
<p>2021 The dcm2niix contributors</p>
