---
title: "csb-promix(1)"
name: "csb-promix"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csb-promix/"
description: "csb-promix – find a mixture of rigid segments or a mixture of conformers in a protein structure ensemble"
---

<p>csb-promix – find a mixture of rigid segments or a mixture of conformers in a protein structure ensemble</p> <h2>DESCRIPTION</h2>
<p>usage: csb-promix [-h] [-K COMPONENTS] [-t {segments,conformers}] infile</p>
<p>ProMix: Take a protein structure ensemble and find a mixture of rigid segments or a mixture of conformers. Writes K copies of the ensemble (for segments) or K subsets of the ensemble (for conformers) as PDB files, each superposed on different components. Reference: Hirsch M, Habeck M. - Bioinformatics. 2008 Oct 1;24(19):2184-92</p> <h3>positional arguments:</h3>
<dl> 
<dt>infile</dt> 
<dd>input PDB file</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-K</b> COMPONENTS, <b>--components</b> COMPONENTS</dt> 
<dd>Number of components (default=-1)</dd> 
<dt><b>-t</b> {segments,conformers}, <b>--type</b> {segments,conformers}</dt> 
<dd>Type of mixture (default=segments)</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
