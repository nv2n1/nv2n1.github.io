---
title: "gh-workflow-view(1)"
name: "gh-workflow-view"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-workflow-view/"
description: "gh-workflow-view – View the summary of a workflow"
---

<p>gh-workflow-view – View the summary of a workflow</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh workflow view [&lt;workflow-id&gt; | &lt;workflow-name&gt; | &lt;filename&gt;] [flags]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b>, <b>--ref</b> <b>&lt;string&gt;</b></dt> 
<dd>The branch or tag name which contains the version of the workflow file you'd like to view  </dd> 
<dt><b>-w</b>, <b>--web</b></dt> 
<dd>Open workflow in the browser  </dd> 
<dt><b>-y</b>, <b>--yaml</b></dt> 
<dd>View the workflow yaml file   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># Interactively select a workflow to view
$ gh workflow view
# View a specific workflow
$ gh workflow view 0451
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-workflow(1)</b></p>
