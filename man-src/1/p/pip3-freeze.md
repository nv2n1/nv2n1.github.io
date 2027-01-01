---
title: "pip3-freeze(1)"
name: "pip3-freeze"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pip3-freeze/"
description: "pip3-freeze – description of pip3 freeze command"
---

<p>pip3-freeze – description of pip3 freeze command</p> <h2>DESCRIPTION</h2>
<p>Output installed packages in requirements format.</p>
<p>packages are listed in a case-insensitive sorted order.</p>
 <h2>USAGE</h2> 
<pre>python -m pip freeze [options]
</pre>
<h2>OPTIONS</h2> <dl> 
<dt><b>-r, --requirement &lt;file&gt;</b></dt> 
<dd>Use the order in the given requirements file and its comments when generating output. This option can be used multiple times. <p>(environment variable: <b>PIP_REQUIREMENT</b>)</p> </dd>
</dl><dl> 
<dt><b>-l, --local</b></dt> 
<dd>If in a virtualenv that has global access, do not output globally-installed packages. <p>(environment variable: <b>PIP_LOCAL</b>)</p> </dd>
</dl><dl> 
<dt><b>--user</b></dt> 
<dd>Only output packages installed in user-site. <p>(environment variable: <b>PIP_USER</b>)</p> </dd>
</dl><dl> 
<dt><b>--path &lt;path&gt;</b></dt> 
<dd>Restrict to the specified installation path for listing packages (can be used multiple times). <p>(environment variable: <b>PIP_PATH</b>)</p> </dd>
</dl><dl> 
<dt><b>--all</b></dt> 
<dd>Do not skip these packages in the output: pip <p>(environment variable: <b>PIP_ALL</b>)</p> </dd>
</dl><dl> 
<dt><b>--exclude-editable</b></dt> 
<dd>Exclude editable package from output. <p>(environment variable: <b>PIP_EXCLUDE_EDITABLE</b>)</p> </dd>
</dl><dl> 
<dt><b>--exclude &lt;package&gt;</b></dt> 
<dd>Exclude specified package from the output <p>(environment variable: <b>PIP_EXCLUDE</b>)</p> </dd>
</dl> <h2>Author</h2>
<p>pip developers</p> <h2>Copyright</h2>
<p>The pip developers</p>
