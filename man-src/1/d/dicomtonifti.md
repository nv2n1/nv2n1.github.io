---
title: "dicomtonifti(1)"
name: "dicomtonifti"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dicomtonifti/"
description: "dicomtonifti – vtk-dicom CLI"
---

<p>dicomtonifti – vtk-dicom CLI</p> <h2>DESCRIPTION</h2> <h3>usage:</h3>
<dl> 
 
<dd>dicomtonifti <b>-o</b> file.nii file1.dcm [file2.dcm ...]</dd> 
 
<dd>dicomtonifti <b>-o</b> directory <b>--batch</b> file1.dcm [file2.dcm ...]</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-o</b> &lt;output.nii[.gz]&gt;</dt> 
<dd>The output file (or directory, if <b>--batch</b>).</dd> 
<dt><b>-z</b> <b>--compress</b></dt> 
<dd>Compress output files.</dd> 
<dt><b>-r</b> <b>--recurse</b></dt> 
<dd>Recurse into subdirectories.</dd> 
<dt><b>-b</b> <b>--batch</b></dt> 
<dd>Do multiple series at once.</dd> 
<dt><b>-s</b> <b>--silent</b></dt> 
<dd>Do not echo output filenames.</dd> 
<dt><b>-v</b> <b>--verbose</b></dt> 
<dd>Verbose error reporting.</dd> 
<dt><b>-L</b> <b>--follow-symlinks</b></dt> 
<dd>Follow symbolic links when recursing.</dd> 
<dt><b>--descrip</b> &lt;text&gt;</dt> 
<dd>Set the NIFTI descrip field to &lt;text&gt;.</dd> 
<dt><b>--fsl</b></dt> 
<dd>Format axial image for use in FSL.</dd> 
<dt><b>--reformat-to-axial</b></dt> 
<dd>Reformat the image into axial orientation.</dd> 
<dt><b>--no-slice-reordering</b></dt> 
<dd>Never reorder the slices.</dd> 
<dt><b>--no-row-reordering</b></dt> 
<dd>Never reorder the rows.</dd> 
<dt><b>--no-column-reordering</b></dt> 
<dd>Never reorder the columns.</dd> 
<dt><b>--no-reordering</b></dt> 
<dd>Never reorder slices, rows, or columns.</dd> 
<dt><b>--no-qform</b></dt> 
<dd>Don't include a qform in the NIFTI file.</dd> 
<dt><b>--no-sform</b></dt> 
<dd>Don't include an sform in the NIFTI file.</dd> 
<dt><b>--time-tag</b></dt> 
<dd>Set the tag to use for time coordinate.</dd> 
<dt><b>--time-delta-tag</b></dt> 
<dd>Set the tag to use for time spacing.</dd> 
<dt><b>--time-delta</b></dt> 
<dd>Force the time spacing to be the given value.</dd> 
<dt><b>--volume</b> N</dt> 
<dd>Set which volume to output (starts at 0).</dd> 
<dt><b>--version</b></dt> 
<dd>Print the version and exit.</dd> 
<dt><b>--help</b></dt> 
<dd>Documentation for dicomtonifti.</dd>
</dl>
<p>This program will convert a DICOM series into a NIfTI file.</p>
<p>It reads the DICOM Position and Orientation metadata, and uses this information to generate qform and sform entries for the NIfTI header, after doing a conversion from the DICOM coordinate system to the NIfTI coordinate system.</p>
<p>By default, it will also reorder the columns of the image so that columns with higher indices are further to the patient's right (or in the case of sagittal images, further anterior). Likewise, rows will be rearranged so that rows with higher indices are superior (or anterior for axial images). Finally, it will reorder the slices so that the column direction, row direction, and slice direction follow the right-hand rule.</p>
<p>It is also possible to reformat the images into the axial orientation via the <b>--reformat-to-axial</b> option This option is mutually exclusive with the no-reordering options. The resulting orientation matrix will be the identity matrix.</p>
<p>If the output NIFTI files are to be used with the FMRIB FSL package, then use the <b>--fsl</b> option to reformat the images to match the standard FSL orientation: axial images with the slices arranged from inferior to superior, column number increasing from right to left, and row number increasing from posterior to anterior. This will also convert the data type from unsigned 16-bit to signed 16-bit if necessary.</p>
<p>The <b>--time-tag</b>, <b>--time-delta-tag</b>, and <b>--time-delta</b> options can be used to tweak the time information. By default, tags such as TriggerTime, TemporalPositionIdentifier, or TriggerTime are used to perform temporal sorting, but <b>--time-tag</b> can be used to explicitly name a tag. The <b>--time-delta-tag</b> option can be used to set which tag gives temporal spacing, if there is no tag that gives the temporal coordinate. The <b>--time-delta</b> option will force the temporal spacing to be a specific value, e.g. 500ms, 2s, or 2600us.</p>
<p>If batch mode is selected, the output file given with &quot;-o&quot; can be constructed from DICOM attributes, by providing the attribute names within curly braces. For example, consider the following: &quot;{PatientID}-{StudyDate}/{SeriesDescription}-{SeriesNumber}.nii&quot; or something similar to produce a hierarchical directory structure. The attributes used in the path should be from the following list:</p>
<dl> 
 
<dd>PatientID, PatientName, PatientBirthDate, PatientSex, StudyID, StudyDescription, StudyDate, StudyTime, StudyInstanceUID, SeriesNumber, SeriesDescription, SeriesInstanceUID, Modality, AccessionNumber.</dd>
</dl>
<p>Here is an example of batch mode that recurses into subdirectories and compresses the output files, putting the results in the current directory:</p>
<p>./obj-aarch64-linux-gnu/bin/dicomtonifti <b>-brz</b> <b>-o</b> {SeriesDescription}-{SeriesNumber}.nii <i>/path/to/dicom/files</i></p> <h2>AUTHOR</h2>
<p>This manual page was written by Mathieu Malaterre &lt;malat@debian.org&gt; for the Debian GNU/Linux system, but may be used by others.</p>
