---
title: "gh-workflow-run(1)"
name: "gh-workflow-run"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-workflow-run/"
description: "gh-workflow-run – Run a workflow by creating a workflow_dispatch event"
---

<p>gh-workflow-run – Run a workflow by creating a workflow_dispatch event</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh workflow run [&lt;workflow-id&gt; | &lt;workflow-name&gt;] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Create a <b>workflow_dispatch</b> event for a given workflow.</p>

<p>This command will trigger GitHub Actions to run a given workflow file. The given workflow file must support an <b>on.workflow_dispatch</b> trigger in order to be run in this way.</p>

<p>If the workflow file supports inputs, they can be specified in a few ways:</p>
<ul> <li>Interactively</li> <li>Via <b>-f/--raw-field</b> or <b>-F/--field</b> flags</li> <li>As JSON, via standard input   </li>
</ul> <h2>OPTIONS</h2>
<dl> 
<dt><b>-F</b>, <b>--field</b> <b>&lt;key=value&gt;</b></dt> 
<dd>Add a string parameter in key=value format, respecting @ syntax (see &quot;gh help api&quot;).  </dd> 
<dt><b>--json</b></dt> 
<dd>Read workflow inputs as JSON via STDIN  </dd> 
<dt><b>-f</b>, <b>--raw-field</b> <b>&lt;key=value&gt;</b></dt> 
<dd>Add a string parameter in key=value format  </dd> 
<dt><b>-r</b>, <b>--ref</b> <b>&lt;string&gt;</b></dt> 
<dd>The branch or tag name which contains the version of the workflow file you'd like to run   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># Have gh prompt you for what workflow you'd like to run and interactively collect inputs
$ gh workflow run
# Run the workflow file 'triage.yml' at the remote's default branch
$ gh workflow run triage.yml
# Run the workflow file 'triage.yml' at a specified ref
$ gh workflow run triage.yml --ref my-branch
# Run the workflow file 'triage.yml' with command line inputs
$ gh workflow run triage.yml -f name=scully -f greeting=hello
# Run the workflow file 'triage.yml' with JSON via standard input
$ echo '{&quot;name&quot;:&quot;scully&quot;, &quot;greeting&quot;:&quot;hello&quot;}' | gh workflow run triage.yml --json
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-workflow(1)</b></p>
