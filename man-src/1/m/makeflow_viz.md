---
title: "makeflow_viz(1)"
name: "makeflow_viz"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makeflow_viz/"
description: "makeflow_viz – visualization of Makeflow workflows"
---

<p><b>makeflow_viz</b> - visualization of Makeflow workflows</p>
 <h2>SYNOPSIS</h2>
<pre><code>makeflow_viz [options] &lt;dagfile&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>makeflow_viz</b> is a collection of tools to graphically display workflows. This includes DOT and PPM.</p>
 <h2>OPTIONS</h2> <h3>Commands</h3>
<dl> 
<dt><b> -v,--version</b></dt> 
<dd>Show version string.</dd> 
<dt><b> -h,--help</b></dt> 
<dd>Show help message.</dd> 
<dt><b> -D,--display=<i>&lt;opt&gt;</i></b></dt> 
<dd>Translate the makeflow to the desired visualization format: <br/> dot DOT file format for precise graph drawing. <br/> ppm PPM file format for rapid iconic display. <br/> cyto Cytoscape format for browsing and customization. <br/> dax DAX format for use by the Pegasus workflow manager. <br/> json JSON representation of the DAG.</dd> 
<dt><b> --</b></dt> 
<dd>Options for dot output:</dd> 
<dt><b> --dot-merge-similar</b></dt> 
<dd>Condense similar boxes</dd> 
<dt><b> --dot-proportional</b></dt> 
<dd>Change the size of the boxes proportional to file size</dd> 
<dt><b> --dot-no-labels</b></dt> 
<dd>Show only shapes with no text labels.</dd> 
<dt><b> --dot-details</b></dt> 
<dd>Display a more detailed graph including an operating sandbox for each task.</dd> 
<dt><b> --dot-task-id</b></dt> 
<dd>Set task label to ID number instead of command.</dd> 
<dt><b> --dot-graph-attr</b></dt> 
<dd>Set graph attributes.</dd> 
<dt><b> --dot-node-attr</b></dt> 
<dd>Set node attributes.</dd> 
<dt><b> --dot-edge-attr</b></dt> 
<dd>Set edge attributes.</dd> 
<dt><b> --dot-task-attr</b></dt> 
<dd>Set task attributes.</dd> 
<dt><b> --dot-file-attr</b></dt> 
<dd>Set file attributes.</dd> 
<dt><b> --</b></dt> 
<dd>The following options for ppm generation are mutually exclusive:</dd> 
<dt><b> --ppm-highlight-row=<i>&lt;row&gt;</i></b></dt> 
<dd>Highlight row <i>&lt;row&gt;</i> in completion grap</dd> 
<dt><b> --ppm-highlight-row=<i>&lt;row&gt;</i></b></dt> 
<dd>Highlight row <i>&lt;row&gt;</i> in completion grap</dd> 
<dt><b> --ppm-highlight-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Highlight node that creates file <i>&lt;file&gt;</i> in completion graph</dd> 
<dt><b> --ppm-highlight-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Highlight node that creates file <i>&lt;file&gt;</i> in completion graph</dd> 
<dt><b> --ppm-highlight-executable=<i>&lt;exe&gt;</i></b></dt> 
<dd>Highlight executable <i>&lt;exe&gt;</i> in completion grap</dd> 
<dt><b> --ppm-highlight-executable=<i>&lt;exe&gt;</i></b></dt> 
<dd>Highlight executable <i>&lt;exe&gt;</i> in completion grap</dd> 
<dt><b> --ppm-show-levels</b></dt> 
<dd>Display different levels of depth in completion graph</dd> 
<dt><b> --</b></dt> 
<dd>Options for JSON output:</dd> 
<dt><b> --json</b></dt> 
<dd>Use JSON format for the workflow specification.</dd> 
<dt><b> --jx</b></dt> 
<dd>Use JX format for the workflow specification.</dd> 
<dt><b> --jx-args=<i>&lt;</i><i>&lt;file&gt;</i><i>&gt;</i><i></i></b></dt> 
<dd>Evaluate the JX input with keys and values in file defined as variables.</dd> 
<dt><b> --jx-args=<i>&lt;</i><i>&lt;file&gt;</i><i>&gt;</i><i></i></b></dt> 
<dd>Evaluate the JX input with keys and values in file defined as variables.</dd> 
<dt><b> --jx-define=<i>&lt;</i><i>&lt;var&gt;</i><i>=</i><i>&lt;expr&gt;</i><i>&gt;</i><i></i></b></dt> 
<dd>Set the JX variable VAR to the JX expression EXPR.</dd> 
<dt><b> --jx-define=<i>&lt;</i><i>&lt;var&gt;</i><i>=</i><i>&lt;expr&gt;</i><i>&gt;</i><i></i></b></dt> 
<dd>Set the JX variable VAR to the JX expression EXPR.     </dd>
</dl> <h2>EXAMPLES</h2>
<p>To produce a DOT representation of the workflow</p>
<dl> 
 
<dd> <pre>makeflow_viz -D dot Makeflow</pre> </dd>
</dl>
<p>To produce a cytoscape representation of the workflow</p>
<dl> 
 
<dd> <pre>makeflow_viz -D cyto Makeflow</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Makeflow User Manual</b></li> <li><b>makeflow(1)</b> <b>makeflow_monitor(1)</b> <b>makeflow_analyze(1)</b> <b>makeflow_viz(1)</b> <b>makeflow_graph_log(1)</b> <b>starch(1)</b> <b>makeflow_ec2_setup(1)</b> <b>makeflow_ec2_cleanup(1)</b>    </li>
</ul>
