---
title: "alignment-draw(1)"
name: "alignment-draw"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alignment-draw/"
description: "alignment-draw – Draw an alignment to HTML, optionally coloring residues by AU."
---

<p><b>alignment-draw</b> - Draw an alignment to HTML, optionally coloring residues by AU.</p> <h2>SYNOPSIS</h2>
<pre><code>alignment-draw alignment [AU file] [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Draw an alignment to HTML, optionally coloring residues by AU.</p> <h2>GENERAL OPTIONS:</h2>
<dl> 
<dt><b>-h</b>, <b>–help</b></dt> 
<dd>produce help message</dd> 
<dt><b>–file</b> <i>arg</i></dt> 
<dd>file with sequences and initial alignment</dd> 
<dt><b>–legend</b></dt> 
<dd>Print a legend showing how color-scheme indicates uncertainty.</dd> 
<dt><b>–show-ruler</b></dt> 
<dd>Print a ruler to show column numbers</dd> 
<dt><b>–column-colors</b></dt> 
<dd>Color-code column ticks by column certainty</dd> 
<dt><b>–AU</b> <i>arg</i></dt> 
<dd>file with alignment uncertainties</dd> 
<dt><b>–show-gaps</b> <i>arg</i> (=yes)</dt> 
<dd>Show gaps</dd> 
<dt><b>–show-letters</b> <i>arg</i> (=yes)</dt> 
<dd>Show letters</dd> 
<dt><b>–show-names</b> <i>arg</i> (=yes)</dt> 
<dd>Show names</dd> 
<dt><b>–gaps-different</b> <i>arg</i> (=yes)</dt> 
<dd>Color gaps in grey.</dd> 
<dt><b>–width</b> <i>arg</i></dt> 
<dd>The number of columns per line</dd> 
<dt><b>–start</b> <i>arg</i></dt> 
<dd>The first column to plot</dd> 
<dt><b>–end</b> <i>arg</i></dt> 
<dd>The last column to plot</dd> 
<dt><b>–format</b> <i>arg</i> (=HTML)</dt> 
<dd>produce a plot in this format</dd> 
<dt><b>–min</b> <i>arg</i></dt> 
<dd>Minimum value of scale function</dd> 
<dt><b>–max</b> <i>arg</i></dt> 
<dd>Maximum value of scale function</dd> 
<dt><b>–color-scheme</b> <i>arg</i></dt> 
<dd>Include a length of how certainties map to colors</dd> 
<dt><b>–scale</b> <i>arg</i> (=LOD)</dt> 
<dd>scale for the uncertainties</dd>
</dl> <h2>EXAMPLES:</h2>
<p>Rainbow+contrast+fade AA+contrast+fade+fade+fade+fade</p> <h2>REPORTING BUGS:</h2>
<p>BAli-Phy online help: <a href="http://www.bali-phy.org/docs.php">http://www.bali-phy.org/docs.php</a>.</p>
<p>Please send bug reports to <a href="mailto:bali-phy-users@googlegroups.com">bali-phy-users@googlegroups.com</a>.</p> <h2>AUTHORS</h2>
<p>Benjamin Redelings.</p>
