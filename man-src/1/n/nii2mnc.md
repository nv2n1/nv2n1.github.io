---
title: "nii2mnc(1)"
name: "nii2mnc"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nii2mnc/"
description: "nii2mnc – convert a NIfTI-1 or Analyze 7.5 format file to a MINC format file."
---

<p>nii2mnc – convert a NIfTI-1 or Analyze 7.5 format file to a MINC format file.</p>
 <h2>SYNOPSIS</h2>
<p>nii2mnc [&lt;options&gt;] &lt;infile&gt; &lt;outfile.mnc&gt;</p><p>nii2mnc -help</p><h2>DESCRIPTION</h2>
<p>The <b>nii2mnc</b> command is used to convert &quot;NIfTI-1&quot; format files to MINC format. The NIfTI-1 format was developed by the members of the Neuroinformatics Technology Initiative's Data Format Working Group (DFWG). The NIfTI-1 format is based upon the Mayo Clinic's Analyze 7.5 format.</p>
<p>The name of the program is derived from the common filename suffixes used for NIfTI-1 and MINC files. NIfTI-1 defines two possible formats, a &quot;header plus raw image&quot; 2-file format, and a single-file format that includes both header information and the image data. As with Analyze 7.5, the 2-file format consists of one file with the suffix &quot;.hdr&quot; and another file with the extension &quot;.img&quot;. In NIfTI-1 single-file format, the two files may be combined into a single file with a &quot;.nii&quot; filename suffix.</p>
 <h2>OPTIONS</h2>
<p>Note that options can be specified in abbreviated form (as long as they are unique) and can be given anywhere on the command line.</p>
 <h2>Output voxel format</h2>
<dl> 
<dt><b>-float</b></dt> 
<dd>Save voxels in 32-bit floating point format</dd> 
<dt><b>-double</b></dt> 
<dd>Save voxels in 64-bit floating point format</dd> 
<dt><b>-byte</b></dt> 
<dd>Save voxels in 8-bit integer format</dd> 
<dt><b>-short</b></dt> 
<dd>Save voxels in 16-bit integer format</dd> 
<dt><b>-int</b></dt> 
<dd>Save voxels in 32-bit integer format</dd> 
<dt><b>-signed</b></dt> 
<dd>Save voxels in signed (2's complement) integer format</dd> 
<dt><b>-unsigned</b></dt> 
<dd>Save voxels in unsigned integer format</dd>
</dl> <h2>Analyze 7.5 specific options</h2>
<dl> 
<dt><b>-transverse</b></dt> 
<dd>Assume data is in ZYX dimension order.</dd> 
<dt><b>-sagittal</b></dt> 
<dd>Assume data is in XZY dimension order.</dd> 
<dt><b>-coronal</b></dt> 
<dd>Assume data is in YZX dimension order.</dd> 
<dt><b>-xyz</b></dt> 
<dd>Assume data is in XYZ dimension order.</dd> 
<dt><b>-zxy</b></dt> 
<dd>Assume data is in ZXY dimension order.</dd> 
<dt><b>-yxz</b></dt> 
<dd>Assume data is in YXZ dimension order.</dd> 
<dt><b>-flipx, -flipy, -flipz</b></dt> 
<dd>Invert the samples along the given axis.</dd>
</dl> <h2>Other options</h2>
<dl> 
<dt><b>-noscanrange</b></dt> 
<dd>Don't scan data to determine valid range.</dd> 
<dt><b>-quiet</b></dt> 
<dd>Quiet operation - do not print progress or debugging information.  </dd>
</dl> <h2>Generic options for all commands</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Print summary of command-line options and abort</dd> 
<dt><b>-version</b></dt> 
<dd>Print the program and library versions and abort  </dd>
</dl> <h2>KNOWN BUGS</h2>
<p>Current handling of NIfTI-1 qform and sform coordinate transforms should probably be revised as the NIfTI group clarifies the correct usage of these fields.</p>
 <h2>SEE ALSO</h2>
<p><i>mnc2nii</i></p>
 <h2>AUTHOR</h2>
<p>Robert Vincent (bert@bic.mni.mcgill.ca) with assistance from the NIfTI-1 library authored by Robert Cox et al.</p>
 <h2>COPYRIGHTS</h2>
<p>Copyrights 2005 by Robert Vincent for the Montreal Neurological Institute.</p>
