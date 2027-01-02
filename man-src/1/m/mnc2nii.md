---
title: "mnc2nii(1)"
name: "mnc2nii"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mnc2nii/"
description: "mnc2nii – convert a MINC format file to a NIfTI-1 or Analyze format file."
---

<p>mnc2nii – convert a MINC format file to a NIfTI-1 or Analyze format file.</p>
 <h2>SYNOPSIS</h2>
<p>mnc2nii [&lt;options&gt;] &lt;infile.mnc&gt; &lt;outfile.mnc&gt;</p><p>mnc2nii -help</p><h2>DESCRIPTION</h2>
<p>The <b>mnc2nii</b> command is used to convert MINC format files to either NIfTI-1 or Analyze format. The NIfTI-1 format was developed by the members of the Neuroinformatics Technology Initiative's Data Format Working Group (DFWG). The NIfTI-1 format is based upon the Mayo Clinic's Analyze 7.5 format.</p>
<p>The name of the program is derived from the common filename suffixes used for NIfTI-1 and MINC files. NIfTI-1 defines two possible formats, a &quot;header plus raw image&quot; 2-file format, and a single-file format that includes both header information and the image data. As with Analyze 7.5, the 2-file format consists of one file with the suffix &quot;.hdr&quot; and another file with the extension &quot;.img&quot;. In NIfTI-1 single-file format, the two files may be combined into a single file with a &quot;.nii&quot; filename suffix.</p>
<p>In addition to the NIfTI-1 formats, <b>mnc2nii</b> can convert MINC files to the Analyze 7.5 format.</p>
 <h2>OPTIONS</h2>
<p>Note that options can be specified in abbreviated form (as long as they are unique) and can be given anywhere on the command line.</p>
 <h2>Output file format</h2>
<dl> 
<dt><b>-dual</b></dt> 
<dd>Save file in NIfTI-1 two-file format (.hdr and .img)</dd> 
<dt><b>-ASCII</b></dt> 
<dd>Save file in non-standard NIfTI-1 ASCII file format</dd> 
<dt><b>-nii</b></dt> 
<dd>Save file in NIfTI-1 single-file format (.nii)</dd> 
<dt><b>-analyze</b></dt> 
<dd>Save file in Analyze 7.5 compatible format</dd>
</dl> <h2>Output voxel format</h2>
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
</dl> <h2>Other options</h2>
<dl> 
<dt><b>-noscanrange</b></dt> 
<dd>Don't scan data to determine valid range.</dd> 
<dt><b>-quiet</b></dt> 
<dd>Quiet operation - do not print progress or debugging information.</dd>
</dl> <h2>Generic options for all commands</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Print summary of command-line options and abort</dd> 
<dt><b>-version</b></dt> 
<dd>Print the program and library versions and abort  </dd>
</dl> <h2>KNOWN BUGS</h2>
<p>Current handling of NIfTI-1 qform and sform coordinate transforms should probably be revised as the NIfTI group clarifies the correct usage of these fields.</p>
 <h2>SEE ALSO</h2>
<p><i>nii2mnc</i></p>
 <h2>AUTHOR</h2>
<p>Robert Vincent (bert@bic.mni.mcgill.ca) with assistance from the NIfTI-1 library authored by Robert Cox et al.</p>
 <h2>COPYRIGHTS</h2>
<p>Copyrights 2005 by Robert Vincent for the Montreal Neurological Institute.</p>
