---
title: "ribbon(1)"
name: "ribbon"
section: "1"
letter: "r"
url: "/docs/linux/man/1-ribbon/"
description: "ribbon – Raster3D molecular graphics package ribbon-drawer"
---

<p>ribbon – Raster3D molecular graphics package ribbon-drawer</p> <h2>SYNOPSIS</h2>
<pre><code>"ribbon" [-h] [-d[0123456]] pdbfile
or
"ribbon" [-h] -d[0123456] - (to take PDB records from stdin)</code></pre><p>Ribbon reads a PDB coordinate file and produces a file on stdout containing Raster3D descriptor records for a ribbon representation constructed from a triangular mesh. The file produced by ribbon may be fed directly to render or it may be combined with descriptor files produced by other Raster3D utilities.</p><h2>EXAMPLES</h2>
<p>To describe a the entire protein chain as a single ribbon colored smoothly from blue at the N-terminus to red at the C-terminus:</p>
<p> <br/> ribbon -d2 protein.pdb | render &gt; chain_picture.png</p>
<p>To color a multi-chain protein with specified colors for each chain:</p>
<p> <br/> cat chaincolors.pdb protein.pdb | ribbon -d5 - &gt; chains.r3d</p> <h2>OPTIONS</h2>
<p><b>-h</b></p>
<p>Suppress header records in output. By default <i>ribbon</i> will produce an output file which starts with header records containing a default set of scaling and processing options. The <i>-h</i> flag will suppress these header records so that the output file contains only triangle descriptors. This option is useful for producing files which describe only part of a scene, and which are to be later combined with descriptor files produced by other programs.</p>
<p><b>-d[0123456]</b></p>
<p>By default <i>ribbon</i> requires interactive input to select ribbon parameters and coloring information. Five default coloring schemes are implemented, however, and these may be selected as a command line option to bypass any interactive input.</p>
<dl> 
<dt> <br/> -d or -d0	same as -d2 below</dt> 
 
<dt> <br/> -d1	solid color ribbon (defaults to blue)</dt> 
 
<dt> <br/> -d2	shade from blue at N-terminus to red at C-terminus</dt> 
 
<dt> <br/> -d3	one surface of ribbon is blue, other surface is grey</dt> 
 
<dt> <br/> -d4	shade front surface from blue to red, back surface is grey</dt> 
 
<dt> <br/> -d5	color separate chains using successive color cards</dt> 
<dd>from input stream. Note that pattern matching on the color records is _not_ done; colors are simply taken sequentially as new chains are encountered.</dd> 
<dt> <br/> -d6	Color by nearest CA atom as taken from the COLOUR</dt> 
<dd>records at the head of the input file  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>The input to <i>ribbon</i> consists of a single text file containing colour information [optional] and atomic coordinates in PDB data bank format. Only CA and carbonyl O atom records are required; all other input atoms are ignored. Ribbon parameters and colouring specified interactively when the program is run. Keyboard interaction may be bypassed by selecting one of the default colouring schemes using the -d flag. A triangular mesh ribbon is output as Raster3D descriptor records. By default the output file contains a set of header records as required by the <i>render</i> program. The header is constructed to include a TMAT matrix corresponding to the transformation matrix contained in file <i>setup.matrix</i> (if it exists), or to the Eulerian angles contained in file <i>setup.angles</i> (if it exists).</p>
<p><i>Ribbon</i> produces a continuous smooth trace of the protein backbone. For more complicated representations of protein secondary structure it is better to use a different program, e.g. MOLSCRIPT, rather than <i>ribbon</i>.</p> <h2>ENVIRONMENT</h2>
<p>The files setup.matrix and setup.angles, if they exist, affect the header records produced by <i>ribbon</i>.</p>
 <h2>SOURCE</h2>
<p><b>anonymous ftp site:	</b> <br/> ftp.bmsc.washington.edu</p>
<p><b>web URL:</b> <br/> http://www.bmsc.washington.edu/raster3d/raster3d.html</p>
<p><b>contact:		</b> <br/> Ethan A Merritt <br/> University of Washington, Seattle WA 98195 <br/> merritt@u.washington.edu</p>
 <h2>SEE ALSO</h2>
<p>MOLSCRIPT(l), render(l), rods(l), balls(l)</p> <h2>AUTHORS</h2>
<p>Original ribbon code written by Phil Evans for the CCP4 version of FRODO. Modification to describe solid ribbons as triangular mesh for Phong shading in Raster3D package by Ethan A Merritt.</p>
