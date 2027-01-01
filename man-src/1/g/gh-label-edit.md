---
title: "gh-label-edit(1)"
name: "gh-label-edit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-label-edit/"
description: "gh-label-edit – Edit a label"
---

<p>gh-label-edit – Edit a label</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh label edit &lt;name&gt; [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Update a label on GitHub.</p>

<p>A label can be renamed using the <b>--name</b> flag.</p>

<p>The label color needs to be 6 character hex value.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--color</b> <b>&lt;string&gt;</b></dt> 
<dd>Color of the label  </dd> 
<dt><b>-d</b>, <b>--description</b> <b>&lt;string&gt;</b></dt> 
<dd>Description of the label  </dd> 
<dt><b>-n</b>, <b>--name</b> <b>&lt;string&gt;</b></dt> 
<dd>New name of the label   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># update the color of the bug label
$ gh label edit bug --color FF0000
# rename and edit the description of the bug label
$ gh label edit bug --name big-bug --description &quot;Bigger than normal bug&quot;
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-label(1)</b></p>
