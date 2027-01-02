---
title: "molecule(6)"
name: "molecule"
section: "6"
letter: "m"
url: "/docs/linux/man/6-molecule/"
description: "molecule – draws 3D molecular structures"
---

<p>molecule – draws 3D molecular structures</p> <h2>SYNOPSIS</h2>
<pre><code>molecule [--display host:display.screen] [--window] [--root] [--window-id number] [--visual visual] [--delay microseconds] [--wander] [--no-wander] [--spin axes] [--no-spin] [--timeout seconds] [--labels] [--no-labels] [--titles] [--no-titles] [--atoms] [--no-atoms] [--bonds] [--no-bonds] [--shells] [--no-shells] [--molecule file-or-directory] [--verbose] [--wireframe] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>molecule</i> program draws several different representations of molecules. Some common molecules are built in, and it can read PDB (Protein Data Base) files as input.</p> <h2>OPTIONS</h2>
<p><i>molecule</i> accepts the following options:</p>
<dl> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--install</b></dt> 
<dd>Install a private colormap for the window.</dd> 
<dt><b>--visual <i>visual</i><i></i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate, CPU load, and polygon count.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Print debugging info on stderr about files being loaded, etc.</dd> 
<dt><b>--wander</b></dt> 
<dd>Move the molecules around the screen.</dd> 
<dt><b>--no-wander</b></dt> 
<dd>Keep the molecule centered on the screen. This is the default.</dd> 
<dt><b>--spin</b></dt> 
<dd>Which axes around which the molecule should spin. The default is &quot;XYZ&quot;, meaning rotate it freely in space. &quot;<b>--spin Z</b>&quot; would rotate the molecule in the plane of the screen while not rotating it into or out of the screen; etc.</dd> 
<dt><b>--no-spin</b></dt> 
<dd>Don't spin it at all: the same as <b>--spin &quot;&quot;</b>.</dd> 
<dt><b>--labels</b></dt> 
<dd>Draw labels on the atoms (or the spot where the atoms would be.) This is the default.</dd> 
<dt><b>--no-labels</b></dt> 
<dd>Do not draw labels on the atoms.</dd> 
<dt><b>--titles</b></dt> 
<dd>Print the name of the molecule and its chemical formula at the top of the screen.</dd> 
<dt><b>--no-titles</b></dt> 
<dd>Do not print the molecule name.</dd> 
<dt><b>--atoms</b></dt> 
<dd>Represent the atoms as shaded spheres of appropriate sizes. This is the default.</dd> 
<dt><b>--no-atoms</b></dt> 
<dd>Do not draw spheres for the atoms: only draw bond lines.</dd> 
<dt><b>--bonds</b></dt> 
<dd>Represent the atomic bonds as solid tubes of appropriate thicknesses. This is the default.</dd> 
<dt><b>--no-bonds</b></dt> 
<dd>Do not draw the bonds: instead, make the spheres for the atoms be larger, for a &quot;space-filling&quot; representation of the molecule.</dd> 
<dt><b>--shells</b></dt> 
<dd>Draw transparent electron shells around the atoms. This only works if bonds are also being drawn.</dd> 
<dt><b>--no-shells</b></dt> 
<dd>Do not draw electron shells. This is the default.</dd> 
<dt><b>--shell-alpha</b></dt> 
<dd>When drawing shells, how transparent to make them. Default 0.4.</dd> 
<dt><b>--wireframe</b></dt> 
<dd>Draw a wireframe rendition of the molecule: this will consist only of single-pixel lines for the bonds, and text labels where the atoms go. This will be very fast.</dd> 
<dt><b>--timeout <i>seconds</i></b></dt> 
<dd>When using the built-in data set, change to a new molecule every this-many seconds. Default is 20 seconds.</dd> 
<dt><b>--molecule <i>file-or-directory</i></b></dt> 
<dd>Instead of using the built-in molecules, read one from the given file. This file must be in PDB (Protein Data Base) format. (Note that it's not uncommon for PDB files to contain only the atoms, with no (or little) information about the atomic bonds.) <p>This can also be a directory, in which case, all of the .pdb files in that directory will be loaded. A new one will be displayed at random every few seconds (as per the <i>--timeout</i> option.)</p> </dd>
</dl>
<p>When the molecule is too large (bigger than about 30 angstroms from side to side), the <i>--label</i> option will be automatically turned off, because otherwise, the labels would overlap and completely obscure the display.</p>
<p>When the molecule is around 150 angstroms from side to side, wireframe mode will be turned on (because otherwise it would be too slow.)</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p>
<p>Documentation on the PDB file format:</p>
<p>https://web.archive.org/web/20070108054535/https%3A//www.wwpdb.org/docs.html <br/> https://web.archive.org/web/19990819134547/https%3A//www.rcsb.org/pdb/docs/format/pdbguide2.2/guide2.2_frame.html</p>
<p>A good source of PDB files: <br/> https://www.umass.edu/microbio/rasmol/whereget.htm</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2005 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;</p>
