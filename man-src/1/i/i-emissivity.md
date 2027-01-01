---
title: "i.emissivity(1)"
name: "i-emissivity"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-emissivity/"
description: "i.emissivity – Computes emissivity from NDVI, generic method for sparse land."
---

<p><i></i><b>i.emissivity</b> - Computes emissivity from NDVI, generic method for sparse land.</p> <h2>KEYWORDS</h2>
<p>imagery, emissivity, land flux, energy balance</p> <h2>SYNOPSIS</h2>
<p>i.emissivity i.emissivity --help i.emissivity input=name output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of the NDVI map [-]</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the output emissivity layer</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.emissivity</i> calculates the emissivity in the longwave radiation spectrum, according to the semi-empirical equation related to NDVI by Caselles et al. (1997), valid in the NDVI range of 0.16 to 0.74 (Bastiaanssen, 1995).</p>
<p>Caselles et al. (1997) give reference (in Table 3 and Figure 2) to both the NDVI range used (0.15 - 0.71) and the corresponding emissivity range used (0.97 - 0.99).</p>
<p>The emissivity is the efficiency of longwave energy returning to the atmosphere from the skin surface. The skin surface receives heat from the thermal infrared radiation of the Sun, through atmospheric interaction. A part is returned to the atmosphere fastly, and another part is kept in the surface skin to be returned later. In more scientific terms, the grey body radiation is equal to the black body radiation times the emissivity.</p> <h2>REFERENCES</h2> <ul> <li>Bastiaanssen, W.G.M., 1995. Estimation of Land surface parameters by remote sensing under clear-sky conditions. PhD thesis, Wageningen University, Wageningen, The Netherlands. (PDF)</li> <li>Caselles, V., C. Coll, and E. Valor, 1997. Land surface emissivity and temperature determination in the whole HAPEX-Sahel area from AVHRR data. International Journal of Remote Sensing 18(5):1009-1027.</li> <li>Rubio, E., V. Caselles, and C. Badenas, 1997. Emissivity measurements of several soils and vegetation types in the 8-14 µm wave band: Analysis of two field methods. Remote Sensing of Environment 59(3): 490-521.</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>i.eb.netrad</i> <i></i></p> <h2>AUTHOR</h2>
<p>Yann Chemin, GRASS Development Team</p> <h2>SOURCE CODE</h2>
<p>Available at: i.emissivity source code (history)</p>
<p>Latest change: Thursday Feb 27 06:04:10 2025 in commit: 0ecd9fd24c0e51fe8a1cd2933f63c8218cc99b47</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
