---
title: "pip3-list(1)"
name: "pip3-list"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pip3-list/"
description: "pip3-list – description of pip3 list command"
---

<p>pip3-list – description of pip3 list command</p> <h2>DESCRIPTION</h2>
<p>List installed packages, including editables.</p>
<p>Packages are listed in a case-insensitive sorted order.</p>
 <h2>USAGE</h2> 
<pre>python -m pip list [options]
</pre>
<h2>OPTIONS</h2> <dl> 
<dt><b>-o, --outdated</b></dt> 
<dd>List outdated packages <p>(environment variable: <b>PIP_OUTDATED</b>)</p> </dd>
</dl><dl> 
<dt><b>-u, --uptodate</b></dt> 
<dd>List uptodate packages <p>(environment variable: <b>PIP_UPTODATE</b>)</p> </dd>
</dl><dl> 
<dt><b>-e, --editable</b></dt> 
<dd>List editable projects. <p>(environment variable: <b>PIP_EDITABLE</b>)</p> </dd>
</dl><dl> 
<dt><b>-l, --local</b></dt> 
<dd>If in a virtualenv that has global access, do not list globally-installed packages. <p>(environment variable: <b>PIP_LOCAL</b>)</p> </dd>
</dl><dl> 
<dt><b>--user</b></dt> 
<dd>Only output packages installed in user-site. <p>(environment variable: <b>PIP_USER</b>)</p> </dd>
</dl><dl> 
<dt><b>--path &lt;path&gt;</b></dt> 
<dd>Restrict to the specified installation path for listing packages (can be used multiple times). <p>(environment variable: <b>PIP_PATH</b>)</p> </dd>
</dl><dl> 
<dt><b>--format &lt;list_format&gt;</b></dt> 
<dd>Select the output format among: columns (default), freeze, or json. The 'freeze' format cannot be used with the --outdated option. <p>(environment variable: <b>PIP_FORMAT</b>)</p> </dd>
</dl><dl> 
<dt><b>--not-required</b></dt> 
<dd>List packages that are not dependencies of installed packages. <p>(environment variable: <b>PIP_NOT_REQUIRED</b>)</p> </dd>
</dl><dl> 
<dt><b>--exclude-editable</b></dt> 
<dd>Exclude editable package from output. <p>(environment variable: <b>PIP_EXCLUDE_EDITABLE</b>)</p> </dd>
</dl><dl> 
<dt><b>--include-editable</b></dt> 
<dd>Include editable package in output. <p>(environment variable: <b>PIP_INCLUDE_EDITABLE</b>)</p> </dd>
</dl><dl> 
<dt><b>--exclude &lt;package&gt;</b></dt> 
<dd>Exclude specified package from the output <p>(environment variable: <b>PIP_EXCLUDE</b>)</p> </dd>
</dl> <h2>Author</h2>
<p>pip developers</p> <h2>Copyright</h2>
<p>The pip developers</p>
