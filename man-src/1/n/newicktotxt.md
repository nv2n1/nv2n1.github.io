---
title: "newicktotxt(1)"
name: "newicktotxt"
section: "1"
letter: "n"
url: "/docs/linux/man/1-newicktotxt/"
description: "njplot – A phylogenetic tree drawing program for biologists newicktops – draw phylogenetic trees into PostScript file"
---

<p>njplot – A phylogenetic tree drawing program for biologists newicktops - draw phylogenetic trees into PostScript file</p> <h2>SYNOPSIS</h2>
<p>njplot [options] tree_file</p><p>newicktops [options] tree_file</p><p>newicktotxt [options] tree_file</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>njplot</b> command.</p>
<p>The <b>newicktops</b> command does exactly the same but needs no X11 display. The output is rendered into a PostScript file.</p>
<p>The <b>newicktotxt</b> command does exactly the same as <b>newicktops</b> but the output is rendered into a text file.</p>
<p>This manual page was rewritten for the Debian GNU/Linux distribution because the original program does not have a manual page.</p>
<p><b>njplot</b> is a tree drawing program able to draw any binary or multi-branched tree expressed in the standard phylogenetic tree format (e.g., the format used by the PHYLIP package). NJplot is especially convenient for rooting the unrooted trees obtained from parsimony, distance or maximum likelihood tree-building methods.</p>
<p>Any rooting of the unrooted tree can be interactively specified using the mouse. NJplot also allows zooming, branch swapping, display of bootstrap scores and saving in the PostScript format. NJplot can therefore be used as a graphical extension of any package of phylogenetic program which employs the standard tree format for storing trees (i.e., with most such packages).</p> <h2>OPTIONS</h2>
<p>There are only the following options which only work in an x-terminal-emulator, but not in console mode:</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Prints out brief help.</dd> 
<dt><b>-us</b></dt> 
<dd>Postscript tree file prepared for US Letter paper size.</dd> 
<dt><b>-psonly</b></dt> 
<dd>No window interface, just write the PostScript tree file.</dd> 
<dt><b>-size n</b></dt> 
<dd>Font size n used for taxon names.</dd> 
<dt><b>-pc n</b></dt> 
<dd>number of pages for PostScript output.</dd> 
<dt><b>-psize widthxheight</b></dt> 
<dd>size of PostScript page expressed as WIDTHxHEIGHT.</dd> 
<dt><b>-lengths</b></dt> 
<dd>Show branch lengths if they appear in tree file.</dd> 
<dt><b>-boot</b></dt> 
<dd>Show bootstrap values if they appear in tree file.</dd> 
<dt><b>-notitle</b></dt> 
<dd>Don't include title in PostScript output.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>unrooted</b>(1).</p> <h2>Word-Wide-Web:</h2>
<p>http://pbil.univ-lyon1.fr/software/njplot.html</p> <h2>AUTHOR:</h2>
<p><i>Manolo Gouy</i> <br/> e-mail: mgouy@biomserv.univ-lyon1.fr</p>
<p>This manual page was written by Dr. Guenter Bechly &lt;gbechly@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
