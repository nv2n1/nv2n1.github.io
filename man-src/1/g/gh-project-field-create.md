---
title: "gh-project-field-create(1)"
name: "gh-project-field-create"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-project-field-create/"
description: "gh-project-field-create – Create a field in a project"
---

<p>gh-project-field-create – Create a field in a project</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh project field-create [&lt;number&gt;] [flags]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--data-type</b> <b>&lt;string&gt;</b></dt> 
<dd>DataType of the new field.: {TEXT|SINGLE_SELECT|DATE|NUMBER}  </dd> 
<dt><b>--format</b> <b>&lt;string&gt;</b></dt> 
<dd>Output format: {json}  </dd> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>--name</b> <b>&lt;string&gt;</b></dt> 
<dd>Name of the new field  </dd> 
<dt><b>--owner</b> <b>&lt;string&gt;</b></dt> 
<dd>Login of the owner. Use &quot;@me&quot; for the current user.  </dd> 
<dt><b>--single-select-options</b> <b>&lt;strings&gt;</b></dt> 
<dd>Options for SINGLE_SELECT data type  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># create a field in the current user's project &quot;1&quot;
gh project field-create 1 --owner &quot;@me&quot; --name &quot;new field&quot; --data-type &quot;text&quot;
# create a field with three options to select from for owner monalisa
gh project field-create 1 --owner monalisa --name &quot;new field&quot; --data-type &quot;SINGLE_SELECT&quot; --single-select-options &quot;one,two,three&quot;
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-project(1)</b></p>
