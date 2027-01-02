---
title: "vff2mnc(1)"
name: "vff2mnc"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vff2mnc/"
description: "vff2mnc – convert set of vff file(s) to one 3D MINC2.0 format file."
---

<p><b>vff2mnc</b> - convert set of vff file(s) to one 3D MINC2.0 format file.</p>
 <h2>SYNOPSIS</h2>
<p>vff2mnc [&lt;options&gt;] &lt;output-file&gt; &lt;input-list&gt;</p><p>vff2mnc -help</p><h2>DESCRIPTION</h2>
<p>The <b>vff2mnc</b> command is used to convert vff format files to MINC2.0 format.</p>
<p>&quot;VFF&quot; stands for &quot;Vextractor File Format&quot;. This format is used for storing vector data between sessions. The vff file contains the image information at the very top in text format and the actual image right after the form feed character '\f' in binary.</p>
  <h2>Output file options</h2>
<dl> 
<dt><b>-noswap</b></dt> 
<dd>Do not swap bytes when creating the MINC2.0 file.  </dd> 
<dt><b>-list</b></dt> 
<dd>Print list of series (don't create files).</dd>
</dl> <h2>Generic options for all commands</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Print summary of command-line options and abort</dd> 
<dt><b>-version</b></dt> 
<dd>Print the program and library versions and abort  </dd>
</dl> <h2>AUTHORS</h2>
<p>Leila Baghdadi (adopted from JG Sled Perl code)</p>
<p>Please direct all complaints and inquiries to Leila Baghdadi</p>
 <h2>BUGS</h2>
<p>Probably many. But must discover them first</p>
  <h2>COPYRIGHTS</h2>
<p>Copyrights 1993-2006 for the Montreal Neurological Institute.</p>
