---
title: "grdecldips(1)"
name: "grdecldips"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grdecldips/"
description: "grdecldips – Compute dip for cells"
---

<p>grdecldips – Compute dip for cells</p> <h2>SYNOPSIS</h2>
<pre><code>grdecldips gridfilename=cornerpointgrid.grdecl [option=value]</code></pre><h2>DESCRIPTION</h2>
<p>Utility for computing dip cell by cell.</p>
<p>Example usage:</p>
<p>grdecldips gridfilename=grid.grdecl mincellvolume=1e-8 listallcells=false output=filename.txt</p> <h2>OPTIONS</h2>
<p><b>mincellcolume</b> Only compute dip for cells with volume larger than specified volume. <br/> <b>listallcells</b> Boolean for listing all cells. <br/> <b>output</b> File name to print output.</p> <h2>REPORTING BUGS</h2>
<p>Report on github repository &lt;https://github.com/OPM/opm-upscaling/issues&gt;</p>
