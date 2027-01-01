---
title: "gh-project-item-edit(1)"
name: "gh-project-item-edit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-project-item-edit/"
description: "gh-project-item-edit – Edit an item in a project"
---

<p>gh-project-item-edit – Edit an item in a project</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh project item-edit [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Edit either a draft issue or a project item. Both usages require the ID of the item to edit.</p>

<p>For non-draft issues, the ID of the project is also required, and only a single field value can be updated per invocation.</p>

<p>Remove project item field value using <b>--clear</b> flag.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--body</b> <b>&lt;string&gt;</b></dt> 
<dd>Body of the draft issue item  </dd> 
<dt><b>--clear</b></dt> 
<dd>Remove field value  </dd> 
<dt><b>--date</b> <b>&lt;string&gt;</b></dt> 
<dd>Date value for the field (YYYY-MM-DD)  </dd> 
<dt><b>--field-id</b> <b>&lt;string&gt;</b></dt> 
<dd>ID of the field to update  </dd> 
<dt><b>--format</b> <b>&lt;string&gt;</b></dt> 
<dd>Output format: {json}  </dd> 
<dt><b>--id</b> <b>&lt;string&gt;</b></dt> 
<dd>ID of the item to edit  </dd> 
<dt><b>--iteration-id</b> <b>&lt;string&gt;</b></dt> 
<dd>ID of the iteration value to set on the field  </dd> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>--number</b> <b>&lt;float32&gt; (default 0)</b></dt> 
<dd>Number value for the field  </dd> 
<dt><b>--project-id</b> <b>&lt;string&gt;</b></dt> 
<dd>ID of the project to which the field belongs to  </dd> 
<dt><b>--single-select-option-id</b> <b>&lt;string&gt;</b></dt> 
<dd>ID of the single select option value to set on the field  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;  </dd> 
<dt><b>--text</b> <b>&lt;string&gt;</b></dt> 
<dd>Text value for the field  </dd> 
<dt><b>--title</b> <b>&lt;string&gt;</b></dt> 
<dd>Title of the draft issue item   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># edit an item's text field value
gh project item-edit --id &lt;item-ID&gt; --field-id &lt;field-ID&gt; --project-id &lt;project-ID&gt; --text &quot;new text&quot;
# clear an item's field value
gh project item-edit --id &lt;item-ID&gt; --field-id &lt;field-ID&gt; --project-id &lt;project-ID&gt; --clear
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-project(1)</b></p>
