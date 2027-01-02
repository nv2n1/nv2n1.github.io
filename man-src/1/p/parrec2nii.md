---
title: "parrec2nii(1)"
name: "parrec2nii"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parrec2nii/"
description: "parrec2nii – convert PARREC image to NIfTI"
---

<p>parrec2nii – convert PARREC image to NIfTI</p> <h2>SYNOPSIS</h2>
<pre><code>parrec2nii [OPTIONS] &lt;PAR files&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Code for PAR/REC to NIfTI converter command</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Make some noise.</dd> 
<dt><b>-o</b> OUTDIR, <b>--output-dir</b>=<i>OUTDIR</i></dt> 
<dd>Destination directory for NIfTI files. Default: current directory.</dd> 
<dt><b>-c</b>, <b>--compressed</b></dt> 
<dd>Whether to write compressed NIfTI files or not.</dd> 
<dt><b>-p</b>, <b>--permit-truncated</b></dt> 
<dd>Permit conversion of truncated recordings. Support for this is experimental, and results *must* be checked afterward for validity.</dd> 
<dt><b>-b</b>, <b>--bvs</b></dt> 
<dd>Output bvals/bvecs files in addition to NIFTI image.</dd> 
<dt><b>-d</b>, <b>--dwell-time</b></dt> 
<dd>Calculate the scan dwell time. If supplied, the magnetic field strength should also be supplied using <b>--field-strength</b> (default 3). The field strength must be supplied because it is not encoded in the PAR/REC format.</dd> 
<dt><b>--field-strength</b>=<i>FIELD_STRENGTH</i></dt> 
<dd>The magnetic field strength of the recording, only needed for <b>--dwell-time</b>. The field strength must be supplied because it is not encoded in the PAR/REC format.</dd> 
<dt><b>-i</b>, <b>--volume-info</b></dt> 
<dd>Export .PAR volume labels corresponding to the fourth dimension of the data. The dimension info will be stored in CSV format with the first row containing dimension labels and the subsequent rows (one per volume), the corresponding indices. Only labels that vary along the 4th dimension are exported (e.g. for a single volume structural scan there are no dynamic labels and no output file will be created).</dd> 
<dt><b>--origin</b>=<i>ORIGIN</i></dt> 
<dd>Reference point of the q-form transformation of the NIfTI image. If 'scanner' the (0,0,0) coordinates will refer to the scanner's iso center. If 'fov', this coordinate will be the center of the recorded volume (field of view). Default: 'scanner'.</dd> 
<dt><b>--minmax</b>=<i>MINMAX</i></dt> 
<dd>Minimum and maximum settings to be stored in the NIfTI header. If any of them is set to 'parse', the scaled data is scanned for the actual minimum and maximum. To bypass this potentially slow and memory intensive step (the data has to be scaled and fully loaded into memory), fixed values can be provided as spaceseparated pair, e.g. '5.4 120.4'. It is possible to set a fixed minimum as scan for the actual maximum (and vice versa). Default: 'parse parse'.</dd> 
<dt><b>--store-header</b></dt> 
<dd>If set, all information from the PAR header is stored in an extension of the NIfTI file header. Default: off</dd> 
<dt><b>--scaling</b>=<i>SCALING</i></dt> 
<dd>Choose data scaling setting. The PAR header defines two different data scaling settings: 'dv' (values displayed on console) and 'fp' (floating point values). Either one can be chosen, or scaling can be disabled completely ('off'). Note that neither method will actually scale the data, but just store the corresponding settings in the NIfTI header, unless non-uniform scaling is used, in which case the data is stored in the file in scaled form. Default: 'dv'</dd> 
<dt><b>--keep-trace</b></dt> 
<dd>Do not discard the diagnostic Philips DTI trace volume, if it exists in the data.</dd> 
<dt><b>--overwrite</b></dt> 
<dd>Overwrite file if it exists. Default: False</dd> 
<dt><b>--strict-sort</b></dt> 
<dd>Use additional keys in determining the order to sort the slices within the .REC file. This may be necessary for more complicated scans with multiple echos, cardiac phases, ASL label states, etc.</dd>
</dl>
