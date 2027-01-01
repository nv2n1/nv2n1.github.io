---
title: "gh-label-create(1)"
name: "gh-label-create"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-label-create/"
description: "gh-label-create – Create a new label"
---

<p>gh-label-create – Create a new label</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh label create &lt;name&gt; [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Create a new label on GitHub, or update an existing one with <b>--force</b>.</p>

<p>Must specify name for the label. The description and color are optional. If a color isn't provided, a random one will be chosen.</p>

<p>The label color needs to be 6 character hex value.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--color</b> <b>&lt;string&gt;</b></dt> 
<dd>Color of the label  </dd> 
<dt><b>-d</b>, <b>--description</b> <b>&lt;string&gt;</b></dt> 
<dd>Description of the label  </dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Update the label color and description if label already exists   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># create new bug label
$ gh label create bug --description &quot;Something isn't working&quot; --color E99695
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-label(1)</b></p>
