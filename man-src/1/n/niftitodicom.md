---
title: "niftitodicom(1)"
name: "niftitodicom"
section: "1"
letter: "n"
url: "/docs/linux/man/1-niftitodicom/"
description: "niftitodicom – vtk-dicom CLI"
---

<p>niftitodicom – vtk-dicom CLI</p> <h2>DESCRIPTION</h2> <h3>usage:</h3>
<dl> 
 
<dd>niftitodicom <b>-o</b> directory file.nii [file.dcm ...]</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-o</b> directory</dt> 
<dd>The output directory.</dd> 
<dt><b>-s</b> <b>--silent</b></dt> 
<dd>Do not print anything while executing.</dd> 
<dt><b>-v</b> <b>--verbose</b></dt> 
<dd>Verbose error reporting.</dd> 
<dt><b>--verbatim</b></dt> 
<dd>Copy source metadata nearly verbatim.</dd> 
<dt><b>--no-reordering</b></dt> 
<dd>Never reorder slices, rows, or columns.</dd> 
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
<dd>Documentation for niftitodicom.</dd>
</dl>
<p>This program will convert a NIfTI file into a DICOM series.</p>
<p>It reads the NIfTI file header and does the best job that it can to generate a series of DICOM files. To help it along, you can provide a DICOM file from the same series on the command line after the NIfTI file, or even better, list all of the DICOM files that were used as the source of the data in the NIfTI file. Study-related meta data will be copied from these DICOM files into the output DICOM files.</p>
<p>Unless the <b>--no-reordering</b> option is provided, it will ensure that the images are in the usual orientation (right is left, posterior is down) by reordering the columns or rows as compared to the NIFTI file.</p>
<p>If the NIFTI file is floating-point, then the data might be rescaled when written to DICOM as 16-bit integers. If any data values are too large to fit into 16 bits, then all the data will be scaled down. If the data values all have a magnitude smaller than 2.05, then all the data will be scaled up by a factor of 1000.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Mathieu Malaterre &lt;malat@debian.org&gt; for the Debian GNU/Linux system, but may be used by others.</p>
