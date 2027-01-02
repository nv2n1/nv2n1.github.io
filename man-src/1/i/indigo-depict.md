---
title: "indigo-depict(1)"
name: "indigo-depict"
section: "1"
letter: "i"
url: "/docs/linux/man/1-indigo-depict/"
description: "indigo-depict – molecule and reaction rendering utility"
---

<p>indigo-depict – molecule and reaction rendering utility</p>
 <h2>SYNOPSIS</h2>
<p>indigo-depict infile.{mol,rxn,cml,smi} outfile.{png,svg,pdf} [parameters]</p><p>indigo-depict infile.{cml,rdf,rdf.gz,sdf,sdf.gz,smi} outfile_%s.{png,svg,pdf} [parameters]</p><p>indigo-depict infile.smi outfile.{cml,mol,rdf,rxn,sdf} [parameters]</p><p>indigo-depict - SMILES outfile.{cml,mol,pdf,png,rxn,svg} [parameters]</p><p>indigo-depict -help</p><h2>DESCRIPTION</h2>
<p><b>indigo-depict</b> is used for depicting molecules.</p>
 <h2>OPTIONS</h2>
<p><b>indigo-depict</b> can read input files or SMILES code from the standard input. These can be followed by one or more of the following parameters.</p>
<dl> 
<dt><b>-w </b><i>&lt;number&gt;</i></dt> 
<dd>Picture width in pixels</dd> 
<dt><b>-h </b><i>&lt;number&gt;</i></dt> 
<dd>Picture height in pixels</dd> 
<dt><b>-bond </b><i>&lt;number&gt;</i></dt> 
<dd>Average bond length in pixels</dd> 
<dt><b>-margins </b><i>&lt;number&gt;</i><b> </b><i>&lt;number&gt;</i></dt> 
<dd>Horizontal and vertical margins, in pixels. No margins by default</dd> 
<dt><b>-thickness </b><i>&lt;number&gt;</i></dt> 
<dd>Set relative thickness factor. Default is <i>1.0</i></dd> 
<dt><b>-linewidth </b><i>&lt;number&gt;</i></dt> 
<dd>Set bond line width factor. Default is <i>1.0</i></dd> 
<dt><b>-label </b><i>&lt;none|hetero|terminal-hetero|all&gt;</i></dt> 
<dd>Set atom label display mode. Default is <i>terminal-hetero</i></dd> 
<dt><b>-hydro </b><i>&lt;on|off&gt;</i></dt> 
<dd>Show implicit hydrogens. Default is <i>on</i></dd> 
<dt><b>-[de]arom</b></dt> 
<dd>Force [de]aromatization</dd> 
<dt><b>-stereo </b><i>&lt;old|ext|none&gt;</i></dt> 
<dd>Stereogroups display mode. Default is <i>old</i></dd> 
<dt><b>-cdbwsa</b></dt> 
<dd>Center double bonds which have an adjacent stereo bond (disabled by default)</dd> 
<dt><b>-query</b></dt> 
<dd>Treat the input as a query molecule or reaction (disabled by default)</dd> 
<dt><b>-smarts</b></dt> 
<dd>Treat the input as a SMARTS query molecule or reaction (disabled by default)</dd> 
<dt><b>-idfield </b><i>&lt;string&gt;</i></dt> 
<dd>SDF/RDF field to be put in place of '%s' in the names of saved files (default is molecule/reaction number)</dd> 
<dt><b>-catalysts </b><i>&lt;above|above-and-below&gt;</i></dt> 
<dd>Reaction catalysts placement w.r.t. the arrow. Default is <i>above-and-below</i></dd> 
<dt><b>-comment </b><i>&lt;string&gt;</i></dt> 
<dd>Text comment to be put above the molecule or reaction. No default value</dd> 
<dt><b>-commentoffset </b><i>&lt;number&gt;</i></dt> 
<dd>Vertical space (in pixels) between the comment and the structure</dd> 
<dt><b>-commentfield </b><i>&lt;string&gt;</i></dt> 
<dd>Use specified SDF/RDF field as a comment</dd> 
<dt><b>-commentname</b></dt> 
<dd>Use molecule/reaction name as a comment</dd> 
<dt><b>-commentsize </b><i>&lt;number&gt;</i></dt> 
<dd>Text comment font size factor relative to bond thickness. Default is <i>6</i></dd> 
<dt><b>-commentpos </b><i>&lt;top|bottom&gt;</i></dt> 
<dd>Text comment position (bottom by default)</dd> 
<dt><b>-commentalign &lt;0..1&gt;</b></dt> 
<dd>Text comment alignment, a float value: <i>0</i> = left, <i>0.5</i> = center, <i>1</i> = right</dd> 
<dt><b>-coloring &lt;on|off&gt;</b></dt> 
<dd>Enable/disable coloring. Default is <i>on</i></dd> 
<dt><b>-hlthick</b></dt> 
<dd>Enable highlighting with thick lines and bold characters</dd> 
<dt><b>-hlcolor </b><i>&lt;red&gt;</i><b> </b><i>&lt;green&gt;</i><b> </b><i>&lt;blue&gt;</i></dt> 
<dd>Enable highlighting with color. Component values must be in range [<i>0..255</i>]</dd> 
<dt><b>-bgcolor </b><i>&lt;red&gt;</i><b> </b><i>&lt;green&gt;</i><b> </b><i>&lt;blue&gt;</i></dt> 
<dd>Set the background color. Component values must be in range [<i>0..255</i>]</dd> 
<dt><b>-basecolor </b><i>&lt;red&gt;</i><b> </b><i>&lt;green&gt;</i><b> </b><i>&lt;blue&gt;</i></dt> 
<dd>Set the default foreground color. Component values must be in range [<i>0..255</i>]</dd> 
<dt><b>-aamcolor </b><i>&lt;red&gt;</i><b> </b><i>&lt;green&gt;</i><b> </b><i>&lt;blue&gt;</i></dt> 
<dd>Set the color of AAM indices. Component values must be in range [<i>0..255</i>]</dd> 
<dt><b>-dsgcolor </b><i>&lt;red&gt;</i><b> </b><i>&lt;green&gt;</i><b> </b><i>&lt;blue&gt;</i></dt> 
<dd>Set the color of data SGroups. Component values must be in range [<i>0..255</i>]</dd> 
<dt><b>-commentcolor </b><i>&lt;red&gt;</i><b> </b><i>&lt;green&gt;</i><b> </b><i>&lt;blue&gt;</i></dt> 
<dd>Set the color of the comment. Component values must be in range [<i>0..255</i>]</dd> 
<dt><b>-atomnumbers</b></dt> 
<dd>Show atom numbers (for debugging purposes only)</dd> 
<dt><b>-bondnumbers</b></dt> 
<dd>Show bond numbers (for debugging purposes only)</dd> 
<dt><b>-onebased</b></dt> 
<dd>Start atom and bond indices from one. Default is from zero</dd> 
<dt><b>-help</b></dt> 
<dd>Print this help message  </dd>
</dl> <h2>EXAMPLES</h2>
<pre><b>indigo-depict infile.mol outfile.png -coloring off -arom</b>
<b>indigo-depict database.sdf molecule_%s.png -idfield cdbregno -thickness 1.1</b>
<b>indigo-depict database.smi database.sdf</b>
<b>indigo-depict - CC.[O-][*-]([O-])=O query.png -query</b>
<b>indigo-depict - OCO&gt;&gt;CC(C)N reaction.rxn</b></pre>
 <h2>AUTHOR</h2>
<p>This manual page was written by Daniel Leidert &lt;dleidert@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
