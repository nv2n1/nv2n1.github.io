---
title: "r.usler(1)"
name: "r-usler"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-usler/"
description: "r.usler – Computes USLE R factor, Rainfall erosivity index."
---

<p><i></i><b>r.usler</b> - Computes USLE R factor, Rainfall erosivity index.</p> <h2>KEYWORDS</h2>
<p>raster, hydrology, rainfall, soil, erosion</p> <h2>SYNOPSIS</h2>
<p>r.usler r.usler --help r.usler input=name output=name method=string [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of annual precipitation raster map [mm/year]</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output USLE R raster map [MJ.mm/ha.hr.year]</dd> 
<dt><b>method</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Name of USLE R equation <br/> Options: <i>roose, morgan, foster, elswaify</i> <br/> Default: <i>morgan</i> <br/> <b>roose</b>: Roosle (1975) <br/> <b>morgan</b>: Morgan (1974) <br/> <b>foster</b>: Foster (1981) <br/> <b>elswaify</b>: El-Swaify (1985)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.usler</i> calculates USLE R factor for Rainfall erosivity. It enables several empirical equations: Roosle (1975), Morgan (1974), Foster(1981) and El-Swaify (1985).</p> <h2>NOTES</h2>
<p><i>r.watershed</i> provides for USLE L, S, LS factors.</p> <h2>EXAMPLE</h2>
<p>TBD.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.uslek,</i> <i>r.watershed</i> <i></i></p> <h2>AUTHORS</h2>
<p>Natialia Medvedeva, SIC-ISDC, Ashgabat, Turkmenistan <br/> Yann Chemin, SIC-ISDC, Ashgabat, Turkmenistan</p> <h2>SOURCE CODE</h2>
<p>Available at: r.usler source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
