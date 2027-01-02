---
title: "xcrysden(1)"
name: "xcrysden"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xcrysden/"
description: "xcrysden – crystalline and molecular structure visualizer"
---

<p>xcrysden – crystalline and molecular structure visualizer</p>
 <h2>SYNOPSIS</h2>
<pre><code>xcrysden [special-options]
xcrysden [special-options] format-options file|directory</code></pre><h2>DESCRIPTION</h2>
<p><b>XCrySDen</b> is a crystalline and molecular structure visualisation program, which aims at display of isosurfaces and contours, which can be superimposed on crystalline structures and interactively rotated and manipulated.</p>
 <h2>SPECIAL OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>Display help message.   </dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display program version information.  </dd> 
<dt><b>-u </b><i>id</i></dt> 
 
<dt><b>--use</b> <i>id</i></dt> 
<dd>Load XCrySDen embedded into container window with window-ID=<i>id</i>.  </dd> 
<dt><b>-r </b><i>dim</i></dt> 
 
<dt><b>--reducedim </b><i>dim</i></dt> 
<dd>Reduce periodic dimension of XSF file to <i>dim</i>. Must be specified before <b>--xsf</b> option, e.g., <b>xcrysden -r</b> 2 <b>--xsf </b><i>file</i>.   </dd> 
<dt><b>-c </b><i>file</i></dt> 
 
<dt><b>--custom </b><i>file</i></dt> 
<dd>Load custom-definitions from a specified file (the syntax is that of <b>~/.xcrysden/custom-definitions</b>).  </dd> 
<dt><b>-a </b><i>file</i></dt> 
 
<dt><b>--attributes </b><i>file</i></dt> 
<dd>Load attributes from file. The format of the attributes file is the following: <p> <br/> <b>ELEMENTCOLOR</b> <br/> <b> </b><i>atomic-number1 red1 blue1 green1</i> <br/> <i> atomic-number2 red2 blue2 green2</i> <br/> <i> </i>... <br/> <b>ELEMENTRADIUS</b> <br/> <b> </b><i>atomic-number1 radius1</i> <br/> <i> atomic-number2 radius2</i> <br/> <i> </i>...</p>   </dd> 
<dt><b>-l </b><i>file</i></dt> 
 
<dt><b>--lights </b><i>file</i></dt> 
<dd>Load lights parameters from XCrySDen's lights formatted file.   </dd>
</dl> <h2>FORMAT OPTIONS</h2>
<dl> 
<dt><b>--xsf </b><i>file</i></dt> 
<dd>Load structure from XCrySDen's-Structure-File (XSF) formatted file.  </dd> 
<dt><b>--animxsf </b><i>file</i></dt> 
 
<dt><b>--axsf </b><i>file</i></dt> 
<dd>Load structures from Animated-XCrySDen's-Structure-File (AXSF) formatted file.  </dd> 
<dt><b>--bxsf </b><i>file</i></dt> 
<dd>Load bands from BXSF (Band-XSF) file and visualize Fermi Surface. 	</dd> 
<dt><b>--xmol </b><i>file</i></dt> 
 
<dt><b>--xyz </b><i>file</i></dt> 
<dd>Load structure from XYZ formatted file.  </dd> 
<dt><b>--pdb </b><i>file</i></dt> 
<dd>Load structure from PDB formatted file.  </dd> 
<dt><b>--gzmat </b><i>file</i></dt> 
<dd>Load structure from Gaussian Z-matrix (requires Open-Babel program).  </dd> 
<dt><b>--gaussian_out </b><i>file</i></dt> 
 
<dt><b>--gxx_out </b><i>file</i></dt> 
 
<dt><b>--g98_out </b><i>file</i></dt> 
<dd>Load structure from Gaussian output file. Only single point calculation and optimization run is supported so far. For the optimization run it is possible to render all the structures that were produced during the run.  </dd> 
<dt><b>--cube </b><i>file</i></dt> 
 
<dt><b>--gXX_cube </b><i>file</i></dt> 
 
<dt><b>--g98_cube </b><i>file</i></dt> 
<dd>Load structure from Gaussian cube file. The cube file should be produced with the Cube=Cards option. Only scalar cube files are supported, that is, Cube=(Cards,Density) or Cube=(Cards,Orbitals) or Cube=(Cards,Potential). Refer to GAUSSIAN manual for the meaning of this keywords.   </dd> 
<dt><b>--orca_out </b><i>file</i></dt> 
<dd>Load structure(s) from Orca output file. Only Geometry optimization outputs were tested so far.   </dd> 
<dt><b>--crystal_inp </b><i>file</i></dt> 
<dd>Load structure from CRYSTAL (<i>http://http://www.crystal.unito.it/</i>) input file.   </dd> 
<dt>--crystal_f9 <i>file</i></dt> 
<dd>Load structure from CRYSTAL (<i>http://http://www.crystal.unito.it/</i>) fortran unit 9.   </dd> 
<dt><b>--wien_struct </b><i>filehead</i>|<i>file</i>|<i>directory</i></dt> 
<dd>Load structure from WIEN2k (<i>http://www.wien2k.at/</i>) struct-file, where: <p> <br/> <i>filehead</i> = name of struct file without <b>.struct</b> extension, <br/> <i>file</i> = filename, <br/> <i>directory</i> = name of case directory.</p>   </dd> 
<dt><b>--wien_kpath </b><i>directory</i>|<i>struct-file</i></dt> 
<dd>Read <i>struct</i> file and render first Brillouin zone with special k-points. K-path can be selected interactively by mouse-clicking the special k-points. User must specify <i>EMIN</i> and <i>EMAX</i> energies and total number of k-points along the path. This number is merely an estimation of total number of k-points, since XCrySDen tries to get very uniform sampling of k-points along the path (don't specify WIEN2k maximum allowed number of k-points, since XCrySDen maight generate few points more).   </dd> 
<dt><b>--wien_renderdensity </b><i>directory</i></dt> 
<dd>Read <i>struct</i>, <i>output</i>, and <i>rho</i> files and renders crystalline structure and precomputed charge density.   </dd> 
<dt><b>--wien_density </b><i>direcory</i></dt> 
<dd>Either 2D or 3D region for charge density calculation is interactively chosen by mouse-clicking. XCrySDen generates <i>in5</i> file(s), calculates and renders charge density either as isolines/colorplanes (2D) or isosurfaces (3D).   </dd> 
<dt><b>--wien_fermisurface </b><i>directory</i></dt> 
<dd>Pop-up a task window for Fermi surface creation. After several steps the Fermi surface is (hopefully) drawn as 3D isosurface.   </dd> 
<dt><b>--fhi_inpini </b><i>file</i></dt> 
<dd>Load structure from FHI98MD <b>inp.ini</b> formatted file.   </dd> 
<dt><b>--fhi_coord </b><i>file</i></dt> 
<dd>Load structure from FHI98MD <b>coord.out</b> formatted file.   </dd> 
<dt><b>--pwi</b></dt> 
 
<dt><b>--pw_inp </b><i>file</i></dt> 
<dd>Load structure from <b>pw.x input</b> file. <b>pw.x</b> is a pseudopotential planewave program of the Quantum-ESPRESSO distribution (<i>http://www.quantum-espresso.org/</i>).  </dd> 
<dt><b>--pwo</b></dt> 
 
<dt><b>--pw_out </b><i>file</i></dt> 
<dd>Load structure from <b>pw.x output</b> file. <b>pw.x</b> is a pseudopotential planewave program of the Quantum-ESPRESSO distribution (<i>http://www.quantum-espresso.org/</i>).   </dd> 
<dt><b>-s </b><i>script</i></dt> 
 
<dt><b>--script </b><i>script</i></dt> 
<dd>Load script from file containing Tcl script.  </dd> 
<dt><b>--os </b><i>script</i></dt> 
 
<dt><b>--oldscript </b><i>script</i></dt> 
<dd>Load old-formatted script (prior to xcrysden-1.6) from file.  </dd> 
<dt><b>--print </b><i>filename</i></dt> 
<dd>Print the displayed structure to a file and exit. This is useful within the shell scripts to achieve &quot;automatic&quot; printing. <p>Example: xcrysden --xsf file.xsf --script state.xcrysden --print file.png</p> <p>In this example &quot;--xsf file.xsf&quot; loads the structure from XSF file, &quot;--script state.xcrysden&quot; setups a desired display (such a script is typically created via File--&gt;Save Current State menu option) and &quot;--print file.png&quot; prints the displayed structure to a file and exits xcrysden.</p>   </dd>
</dl> <h2>SEE ALSO</h2>
<p>Fore more information about <b>XCrySDen</b>, see: <br/> <i>http://www.xcrysden.org/</i>.</p>
<p>Further documentation is available at: <br/> <i>http://www.xcrysden.org/Documentation.html</i>.</p>

 <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996--2019 Anton Kokalj</p>

<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version. You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307, USA.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
