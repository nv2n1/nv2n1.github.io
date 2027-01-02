---
title: "makeflow_linker(1)"
name: "makeflow_linker"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makeflow_linker/"
description: "makeflow_linker – automatic dependency location for workflows"
---

<p><b>makeflow_linker</b> - automatic dependency location for workflows</p>
 <h2>SYNOPSIS</h2>
<pre><code>makeflow_linker [options] &lt;workflow_description&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>makeflow_linker</b> is a tool for automatically determining dependencies of workflows. It accepts a workflow description, currently Makeflow syntax is required, and recursively determines the dependencies and produces a self-contained package. <b>makeflow_linker</b> supports Python, Perl, and shared libraries.</p>

<p><b>makeflow_linker</b> finds dependencies by static analysis. eval and other dynamic code loading may obscure dependencies causing <b>makeflow_linker</b> to miss some critical dependencies. Therefore it is recommended to avoid these techniques when desiging a workflow.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> --dry-run</b></dt> 
<dd>Run without creating directories or copying dependencies.</dd> 
<dt><b> -h,--help</b></dt> 
<dd>Show this help screen.</dd> 
<dt><b> -n,--use-named</b></dt> 
<dd>Do not copy files which are part of a named dependency, e.g. standard libraries.</dd> 
<dt><b> -o,--output=<i>&lt;directory&gt;</i></b></dt> 
<dd>Specify output directory.</dd> 
<dt><b> --verbose</b></dt> 
<dd>Output status during run.</dd> 
<dt><b> -v,--version</b></dt> 
<dd>Display version information.   </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure (typically permission errors), returns non-zero.</p>
 <h2>BUGS</h2>
<ul> <li>The makeflow_linker does not check for naming collisions beyond the initial workflow inputs.</li> <li>The makeflow_linker relies on regex parsing of files   </li>
</ul> <h2>EXAMPLES</h2>
<p>Package a workflow:</p>
<dl> 
 
<dd> <pre>makeflow_linker -o example_mf example.mf</pre> </dd>
</dl>
<p>Run packaged workflow:</p>
<dl> 
 
<dd> <pre>makeflow example_mf/example.mf</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<dl> 
<dt>•</dt> 
<dd><b>makeflow(1)</b> <a href="/docs/linux/man/1-perl/">perl</a>(1), <a href="/docs/linux/man/1-python/">python</a>(1), <a href="/docs/linux/man/1-ldd/">ldd</a>(1)    </dd>
</dl>
