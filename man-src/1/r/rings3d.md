---
title: "rings3d(1)"
name: "rings3d"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rings3d/"
description: "rigns3d – produces a file of ring-filling triangles from a PDB file"
---

<p>rigns3d – produces a file of ring-filling triangles from a PDB file</p>
 <h2>SYNOPSIS</h2>
<p>rings3d [-bases] [-protein] [-sugars] &lt; infile.pdb &gt; outfile.r3d</p><p>rings3d searches through a PDB file looking for residues containing 5- or 6-membered rings, then produces a Raster3D output file of ring-filling triangles.</p><p>rings3d matches residue types from an internal list of residue and atom names. It will fail to find residues not in its list, and fail to recognize atoms with non-standard names.</p><h2>EXAMPLES</h2>
<p>render a DNA molecule with the bases filled in:</p>
<p> <br/> cat $R3D_LIB/dna.colours dna.pdb | rods -radius 0.05 &gt; temp.1 <br/> rings3d -bases &lt; dna.pdb &gt; temp.2 <br/> cat temp.1 temp.2 | render -tiff dna.tiff</p> <h2>OPTIONS</h2>
<p><b>-bases</b></p>
<p>Fills in purine and pyrimidine rings from A C G T U residues.</p>
<p><b>-protein</b></p>
<p>Fills in sidechain rings of HIS PHE TRP and TYR residues.</p>
<p><b>-sugars</b></p>
<p>[This is the default] Fills in pyranose rings of GAL GLC NAG NGA MAN SIA residues.</p>
 <h2>BUGS</h2>
<p><b>limited residue types</b></p>
<p>The database of residue types should be kept externally, so you don't have to rebuild the program to add a new type. There should be an option to search for ring systems in un-recognized residue types. <b>crinkled planes</b></p>
<p>There should be an option to do a least-squares best plane through supposedly flat rings. Then again, seeing a crease in a &quot;flat&quot; ring may force people to consider whether their planarity restraints are tight enough.</p>
 <h2>SOURCE</h2>
<p><b>anonymous ftp site:	</b> <br/> ftp.bmsc.washington.edu</p>
<p><b>web URL:</b> <br/> http://www.bmsc.washington.edu/raster3d/raster3d.html</p>
<p><b>contact:		</b> <br/> Ethan A Merritt <br/> Dept of Biological Structure Box 357742 <br/> University of Washington, Seattle WA 98195 <br/> merritt@u.washington.edu</p>
 <h2>SEE ALSO</h2>
<p>Raster3D(l)</p> <h2>AUTHORS</h2>
<p>Ethan A Merritt.</p>
<p>This manual page was written by Nelson A. de Oliveira &lt;naoliv@gmail.com&gt;, for the Debian project (but may be used by others).</p>
