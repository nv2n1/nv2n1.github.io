---
title: "rods(1)"
name: "rods"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rods/"
description: "rods – Raster3D preprocessor for ball-and-stick models"
---

<p>rods – Raster3D preprocessor for ball-and-stick models</p> <h2>SYNOPSIS</h2>
<p>rods [-h] [-b] [-radius R] [-Bcolor Bmin Bmax]</p><p>Rods reads a file describing atom colours and/or a PDB coordinate file and produces a file containing Raster3D descriptor records. The file produced by rods may be fed directly to render or it may be combined with descriptor files produced by other Raster3D utilities.</p><h2>EXAMPLES</h2>
<p>To describe a simple bonds-only model coloured by residue type:</p>
<p> <br/> cat mycolours.pdb protein.pdb | rods | render &gt; mypicture.png</p>
<p>To render the same molecule as ball-and-stick:</p>
<p> <br/> cat mycolours.pdb protein.pdb | rods -b | render &gt; mypicture.png</p> <h2>OPTIONS</h2>
<p><b>-h</b></p>
<p>Suppress header records in output. By default <i>rods</i> will produce an output file which starts with header records containing a default set of scaling and processing options. The <i>-h</i> flag will suppress these header records so that the output file contains only object descriptors. This option is useful for producing files which describe only part of a scene, and which are to be later combined with descriptor files produced by other programs.</p>
<p><b>-b</b></p>
<p>By default <i>rods</i> will describe bonds only; the -b flag will cause it to include spheres at the atom positions also, yielding a ball-and-stick representation.</p>
<p><b>-radius R</b></p>
<p>By default <i>rods</i> will draw bonds as cylinders with a 0.2A radius. The radius option allows you to change this cylindrical radius.</p>
<p><b>-Bcolor Bmin Bmax</b></p>
<p>Assign colors based on B values rather than from atom or residue types. Atoms with B &lt;= Bmin will be colored dark blue; atoms with B &gt;= Bmax will be colored light red; atoms with Bmin &lt; B &lt; Bmax will be assigned colors shading smoothly through the spectrum from blue to red.</p>
 <h2>DESCRIPTION</h2>
<p>The input to <i>rods</i> consists of a single text file containing colour information and atomic coordinates in PDB data bank format. Coordinates are output as Raster3D descriptor records with colours and sphere radii assigned according to the COLO records described below. Ball-and-stick figures have atoms drawn at 0.2 * VanderWaals radius, connected by rods with a default 0.2A cylindrical radius. Bonds are drawn for atoms which lie closer to each other than 0.6 * (sum of VanderWaals radii). By default the output file contains a set of header records as required by the <i>render</i> program. The header is constructed to include a TMAT matrix corresponding to the transformation matrix contained in file <i>setup.matrix</i> (if it exists), or to the Eulerian angles contained in file <i>setup.angles</i> (if it exists).</p>

<p>Colours are assigned to atoms using a matching process, using COLOUR records prepended to the input PDB file. If no COLOUR records are present in the input file, atoms will receive default CPK colors (C=grey, O=red, N=blue, S=yellow, P=green, other=magenta). Raster3D uses a pseudo-PDB record type with the same basic layout as the above but with COLO in the first 4 columns:</p>
<p> <br/> Columns</p>
<p> <br/> 1 - 4 COLO</p>
<p> <br/> 7 - 30 Mask (described below)</p>
<p> <br/> 31 - 38 Red component</p>
<p> <br/> 39 - 46 Green component</p>
<p> <br/> 47 - 54 Blue component</p>
<p> <br/> 55 - 60 van der Waals radius in Angstroms</p>
<p> <br/> 61 - 80 Comments</p>
<p>Note that the Red, Green, and Blue components are in the same positions as the X, Y, and Z components of an ATOM or HETA record, and the van der Waals radius goes in place of the Occupancy. The Red, Green, and Blue components must all be in the range 0 to 1.</p>
<p>The Mask field is used in the matching process as follows. First the program reads in and stores all the ATOM, HETA, and COLO records in input order. Then it goes through each stored ATOM/HETA record in turn, and searches for a COLO record that matches the ATOM/HETA record in all of columns 7 through 30. The first such COLO record to be found determines the colour and radius of the atom.</p>
<p>In order that one COLO record can provide colour and radius specifications for more than one atom (e.g., based on residue or atom type, or any other criterion for which labels can be given somewhere in columns 7 through 30), the &quot;#&quot; symbol is used as a wildcard. I.e. a # in a COLO record matches any character in the corresponding column in an ATOM or HETA record. All other characters must match literally to count as a match. Note that the very last COLO record in the input should have # symbols in all of columns 7 through 30 in order to provide a colour for any atom whose ATOM/HETA record fails to match any previous COLO record. This idea of matching masks for colour specifications is due to Colin Broughton.</p>
 <h2>ENVIRONMENT</h2>
<p>The files setup.matrix and setup.angles, if they exist, affect the header records produced by <i>rods</i>.</p>
 <h2>SOURCE</h2>
<p><b>web URL:</b> <br/> http://www.bmsc.washington.edu/raster3d/raster3d.html</p>
<p><b>contact:		</b> <br/> Ethan A Merritt <br/> University of Washington, Seattle WA 98195 <br/> merritt@u.washington.edu</p>
 <h2>SEE ALSO</h2>
<p>render(l), ribbon(l), balls(l)</p> <h2>AUTHORS</h2>
<p>	Ethan A Merritt</p>
