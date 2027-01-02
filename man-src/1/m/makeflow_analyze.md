---
title: "makeflow_analyze(1)"
name: "makeflow_analyze"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makeflow_analyze/"
description: "makeflow_analyze – analysis of Makeflow workflows"
---

<p><b>makeflow_analyze</b> - analysis of Makeflow workflows</p>
 <h2>SYNOPSIS</h2>
<pre><code>makeflow_analyze [options] &lt;dagfile&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>makeflow_analyze</b> is a collection of tools to provide insight into the structure of workflows. This includes syntax analysis and dag statistics.</p>
 <h2>OPTIONS</h2> <h3>Commands</h3>
<dl> 
<dt><b> -b,--bundle-dir=<i>&lt;directory&gt;</i></b></dt> 
<dd>Create portable bundle of workflow.</dd> 
<dt><b> -h,--help</b></dt> 
<dd>Show this help screen.</dd> 
<dt><b> -I,--show-input</b></dt> 
<dd>Show input files.</dd> 
<dt><b> -k,--syntax-check</b></dt> 
<dd>Syntax check.</dd> 
<dt><b> -O,--show-output</b></dt> 
<dd>Show output files.</dd> 
<dt><b> -v,--version</b></dt> 
<dd>Show version string.   </dd>
</dl> <h2>EXAMPLES</h2>
<p>Analyze the syntax of a workflow:</p>
<dl> 
 
<dd> <pre>makeflow_analyze -k Makeflow</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Makeflow User Manual</b></li> <li><b>makeflow(1)</b> <b>makeflow_monitor(1)</b> <b>makeflow_analyze(1)</b> <b>makeflow_viz(1)</b> <b>makeflow_graph_log(1)</b> <b>starch(1)</b> <b>makeflow_ec2_setup(1)</b> <b>makeflow_ec2_cleanup(1)</b>    </li>
</ul>
