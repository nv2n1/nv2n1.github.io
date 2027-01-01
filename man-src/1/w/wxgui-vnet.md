---
title: "wxGUI.vnet(1)"
name: "wxgui-vnet"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wxgui-vnet/"
description: "wxGUI.vnet – Vector Network Analysis Tool is graphical front-end for v.net* modules."
---

<h2>KEYWORDS</h2>
<p>vector, network, vector</p> <h2>DESCRIPTION</h2>
<p><b>Vector Network Analysis Tool</b> is graphical front-end for v.net* modules. It allows perform network analysis directly in <i>wxGUI</i> without need to use command line. The tool can be launched from Layer Manager menu <i>Vector → Network analysis → Vector network analysis</i> <i>tool</i> or from Map Display toolbar <i>Analyse map → Vector</i> <i>network analysis tool</i> .</p>
<p>Subsets for nearest centers (<i>v.net.alloc</i>)</p>
<p><i>Vector Network Analysis Tool</i> currently allows you to:</p> <dl> 
<dt>•</dt> 
<dd>perform these network analyses:</dd>
</dl> <ul> <li>Shortest path (<i>v.net.path</i>)</li> <li>Salesman (<i>v.net.salesman</i>)</li> <li>Flow (<i>v.net.flow</i>)</li> <li>Allocate subnets for nearest centers (<i>v.net.alloc</i>)</li> <li>Steiner tree for the network and given terminals (<i>v.net.distance</i>)</li> <li>Splits net by cost isolines (<i>v.net.iso</i>)</li>
</ul> <ul> <li>show and set all data needed for the analysis (points, attribute tables, compute costs)</li> <li>show analysis results (maps and it’s attribute tables)</li> <li>snapping to nodes</li> <li>browse previous analysis results</li>
</ul> <h2>NOTES</h2>
<p>The tool is split into tabs. Every tab represents some functionality:</p>
<dl> 
<dt><b>Parameters</b> tab</dt> 
<dd>It is used for setting vector map and it’s layer on which analysis will be done. Also it is possible to set columns with cost values from attribute table connected to particular layer.</dd> 
<dt><b>Points</b> tab</dt> 
<dd>It manages points, which are used for analysis.</dd> 
<dt><b>Output</b> tab</dt> 
<dd>There is a output console, which shows information about running analysis.</dd> 
<dt><b>Input tables</b> tab</dt> 
<dd>When existing vector map and it’s existing layers are set in <i>Parameters</i> tab, this tab is dynamically added. It shows attribute tables of node and arc layers, which were chosen for analysis. It is also possible to compute cost values in this tab. This can be done by right mouse button click on column label. Then from pop-up menu choose <i>Add column</i>, where new column for cost values can be created. After that by right mouse button click on the added column label can be chosen item <i>Field</i> <i>calculator</i>. This tool computes cost values.</dd> 
<dt><b>Result tables</b> tab</dt> 
<dd>The result of vector network analysis is always a vector map. Some vector network analysis results can also include attribute tables. If such a table is connected to the result map, this tab is shown and with it you can browse the data.</dd>
</dl> <h2>KNOWN ISSUES</h2>
<p>When some change is done in layer tree of Map Display, temporary vector map representing result of analysis is not rendered (use <i>Show result</i> button in toolbar to render it again).</p> <h2>SEE ALSO</h2>
<p><i></i> <i>wxGUI,</i> <i>wxGUI components</i> <i></i></p>
<p>See list of vector network modules.</p>
<p>See also the user wiki page including video tutorial.</p> <h2>AUTHOR</h2>
<p>Stepan Turek, Google Summer of Code 2012 (mentor: Martin Landa)</p> <h2>SOURCE CODE</h2>
<p>Available at: wxGUI Vector Network Analysis Tool source code (history)</p>
<p>Accessed: Friday May 08 10:38:23 2026</p>
<p>Main index | Wxgui index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
