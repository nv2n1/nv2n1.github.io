---
title: "makeflow_monitor(1)"
name: "makeflow_monitor"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makeflow_monitor/"
description: "makeflow_monitor – Makeflow log monitor"
---

<p><b>makeflow_monitor</b> - Makeflow log monitor</p>
 <h2>SYNOPSIS</h2>
<pre><code>makeflow_monitor [options] &lt;makeflowlog&gt;</code></pre><h2>DESCRIPTION</h2>
<p>makeflow_monitor is simple <b>Makeflow</b> log monitor that displays the progress and statistics of a workflow based on the provided <i>&lt;makeflowlog&gt;</i>. Once started, it will continually monitor the specified <i>&lt;makeflowlogs&gt;</i> for new events and update the progress display.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> -h</b></dt> 
<dd>Show this help message and exit.</dd> 
<dt><b> -f <i>&lt;format&gt;</i></b></dt> 
<dd>Output format to emit.</dd> 
<dt><b> -t <i>&lt;seconds&gt;</i></b></dt> 
<dd>Timeout for reading the logs.</dd> 
<dt><b> -m <i>&lt;minimum&gt;</i></b></dt> 
<dd>Mininum number of tasks.</dd> 
<dt><b> -S</b></dt> 
<dd>Sort logs by progress.</dd> 
<dt><b> -P</b></dt> 
<dd>Parse dag for node information.</dd> 
<dt><b> -H</b></dt> 
<dd>Hide finished makeflows.  </dd>
</dl>
<p>Currently, the only supported <i>&lt;format&gt;</i> is &quot;text&quot;, which means makeflow_monitor will display the progress of the workflows directly to the console.</p>
<p>Additionally, the -P parameter current does not do anything.</p>
 <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>Monitor a <b>Makeflow</b> log:</p>
<dl> 
 
<dd> <pre>makeflow_monitor Makeflow.makeflowlog</pre> </dd>
</dl>
<p>Monitor multiple <b>Makeflow</b> logs and hide finished workflows:</p>
<dl> 
 
<dd> <pre>makeflow_monitor -H */*.makeflowlog</pre> </dd>
</dl>
<p>Monitor multiple <b>Makeflow</b> logs under current directory and only display currently running workflows with a minimum of 4 tasks:</p>
<dl> 
 
<dd> <pre>find . -name '*.makeflowlog' | xargs makeflow_monitor -m 4 -H</pre> </dd>
</dl>
<p>The example above is useful for hierarchical workflows.</p>
 <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>
<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Makeflow User Manual</b></li> <li><b>makeflow(1)</b> <b>makeflow_monitor(1)</b> <b>makeflow_analyze(1)</b> <b>makeflow_viz(1)</b> <b>makeflow_graph_log(1)</b> <b>starch(1)</b> <b>makeflow_ec2_setup(1)</b> <b>makeflow_ec2_cleanup(1)</b>    </li>
</ul>
