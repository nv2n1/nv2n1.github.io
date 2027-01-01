---
title: "i.cca(1)"
name: "i-cca"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-cca/"
description: "i.cca – Canonical components analysis (CCA) program for image processing."
---

<p><i></i><b>i.cca</b> - Canonical components analysis (CCA) program for image processing.</p> <h2>KEYWORDS</h2>
<p>imagery, statistics, CCA, canonical components analysis</p> <h2>SYNOPSIS</h2>
<p>i.cca i.cca --help i.cca group=name subgroup=name signature=name output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>group</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input imagery group</dd> 
<dt><b>subgroup</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input imagery subgroup</dd> 
<dt><b>signature</b>=<i>name</i> <b>[required]</b></dt> 
<dd>File containing spectral signatures</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output raster map prefix name</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>i.cca</b> is an image processing program that takes any number of (raster) band files and a signature file, and outputs the same number of raster band files transformed to provide maximum separability of the categories indicated by the signatures. This implementation of the canonical components transformation is based on the algorithm contained in the LAS image processing system. CCA is also known as &quot;Canonical components transformation&quot;.</p>
<p>Typically the user will use the <i>g.gui.iclass</i> program to collect a set of signatures and then pass those signatures along with the raster band files to <i>i.cca</i>. The raster band file names are specified on the command line by giving the group and subgroup that were used to collect the signatures.</p>
<p>The output raster map names are built by appending a &quot;.1&quot;, &quot;.2&quot;, etc. to the output raster map name specified on the command line.</p> <h3>Parameters:</h3>
<dl> 
<dt><b>group=</b><i>name</i> </dt> 
<dd>Name of the imagery group to which the raster band files used belong.</dd> 
<dt><b>subgroup=</b><i>name</i> </dt> 
<dd>Name of the imagery subgroup to which the raster band files used belong.</dd> 
<dt><b>signature=</b><i>name</i> </dt> 
<dd>Name of an ASCII file containing spectral signatures.</dd> 
<dt><b>output=</b><i>name</i> </dt> 
<dd>Output raster map prefix name. The output raster map layer names are built by appending a &quot;.1&quot;, &quot;.2&quot;, etc. onto the <i>output</i> name specified by the user.</dd>
</dl> <h2>NOTES</h2>
<p><i>i.cca</i> respects the current geographic region definition and the current mask setting while performing the transformation.</p> <h2>REFERENCES</h2>
<p>Schowengerdt, Robert A. <b>Techniques for Image Processing and</b> <b>Classification in Remote Sensing</b>, Academic Press, 1983.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.gui.iclass,</i> <i>i.gensig,</i> <i>i.cluster,</i> <i>i.pca,</i> <i>r.covar,</i> <i>r.mapcalc</i> <i></i></p> <h2>AUTHORS</h2>
<p>David Satnik, GIS Laboratory, Central Washington University <br/> Ali R. Vali, University of Texas <br/> Semantic label support: Maris Nartiss, University of Latvia</p> <h2>SOURCE CODE</h2>
<p>Available at: i.cca source code (history)</p>
<p>Latest change: Friday Aug 08 09:39:19 2025 in commit: ed72c71d8580e872cd6fd345c84a15c324764465</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
