---
title: "dicomtodicom(1)"
name: "dicomtodicom"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dicomtodicom/"
description: "dicomtodicom – vtk-dicom CLI"
---

<p>dicomtodicom – vtk-dicom CLI</p> <h2>DESCRIPTION</h2> <h3>usage:</h3>
<dl> 
 
<dd>dicomtodicom <b>-o</b> directory file.dcm ...</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-o</b> directory</dt> 
<dd>The output directory.</dd> 
<dt><b>-s</b> <b>--silent</b></dt> 
<dd>Do not print anything while executing.</dd> 
<dt><b>-v</b> <b>--verbose</b></dt> 
<dd>Verbose error reporting.</dd> 
<dt><b>--resample</b></dt> 
<dd>Resample to produce square pixels.</dd> 
<dt><b>--axial</b></dt> 
<dd>Produce axial slices.</dd> 
<dt><b>--coronal</b></dt> 
<dd>Produce coronal slices.</dd> 
<dt><b>--sagittal</b></dt> 
<dd>Produce sagittal slices.</dd> 
<dt><b>--series-description</b></dt> 
<dd>Textual description of the series.</dd> 
<dt><b>--series-number</b></dt> 
<dd>The series number to use.</dd> 
<dt><b>--modality</b></dt> 
<dd>The modality: MR or CT or SC.</dd> 
<dt><b>--uid-prefix</b></dt> 
<dd>A DICOM uid prefix (optional).</dd> 
<dt><b>--version</b></dt> 
<dd>Print the version and exit.</dd> 
<dt><b>--help</b></dt> 
<dd>Documentation for dicomtodicom.</dd>
</dl>
<p>This program allows adjustment of a DICOM series.</p>
<p>In its most basic functionality, this command reads a DICOM series and then writes it out with a new UID. It strips out any meta data that is not recognized as part of the SOP class that it is writing. In other words, its main purpose is to coerce the data to fit the requested SOP class.</p>
<p>Currently, only three output SOP classes can be written: Secondary Capture, CT, and MR. Enhanced CT and Enhanced MR cannot be written, but they can be read, therefore this program can be used to convert enhanced single-file CT and MR DICOM into a series of DICOM files.</p>
<p>The written data has the ImageType set to DERIVED\SECONDARY\OTHER and has a new series number and name. It isn't meant to replace the original data, it is simply meant to coerce the data into a format that might be more compatible with other software.</p>
<p>Reformatting of the data (MPR) is permitted during the conversion. This is an experimental feature and causes most per-instance meta data to be discarded. Reformatting can be combined with resampling to produce an output with square pixels via Lanczos interpolation.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Mathieu Malaterre &lt;malat@debian.org&gt; for the Debian GNU/Linux system, but may be used by others.</p>
