---
title: "hypothesis-client-annotations-update(1)"
name: "hypothesis-client-annotations-update"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hypothesis-client-annotations-update/"
description: "hypothesis-client annotations update – Update an existing annotation"
---

<p>hypothesis-client annotations update – Update an existing annotation</p> <h2>SYNOPSIS</h2>
<pre><code>hypothesis-client annotations update [OPTIONS] &lt;ID&gt; [URI]</code></pre><h2>DESCRIPTION</h2>
<p>Update an existing annotation</p> <h3>Arguments:</h3>
<dl> 
 
<dd>&lt;ID&gt;</dd> 
 
<dd>unique ID of the annotation to update</dd> 
 
<dd>[URI]</dd> 
 
<dd>URI that this annotation is attached to.</dd> 
 
<dd>Can be a URL (a web page address) or a URN representing another kind of resource such as DOI (Digital Object Identifier) or a PDF fingerprint.</dd> 
 
<dd>[default: ]</dd>
</dl> <h2>OPTIONS</h2>
<p><b>--text</b> &lt;TEXT&gt;</p>
<dl> 
 
<dd>Annotation text / comment given by user</dd> 
 
<dd>This is NOT the selected text on the web-page</dd> 
 
<dd>[default: ]</dd>
</dl>
<p><b>--tags</b> &lt;TAGS&gt;</p>
<dl> 
 
<dd>Tags attached to the annotation</dd>
</dl>
<p><b>--group</b> &lt;GROUP&gt;</p>
<dl> 
 
<dd>The unique identifier for the annotation's group.</dd> 
 
<dd>If an annotation is a reply to another annotation (see `references`), this field will be ignored ??? replies belong to the same group as their parent annotations.</dd> 
 
<dd>[default: ]</dd>
</dl>
<p><b>--references</b> &lt;REFERENCES&gt;</p>
<dl> 
 
<dd>Annotation IDs for any annotations this annotation references (e.g. is a reply to)</dd>
</dl>
<p><b>-o</b>, <b>--file</b> &lt;FILE&gt;</p>
<dl> 
 
<dd>write updated annotation to this file in JSON format</dd>
</dl>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Print help (see a summary with '-h')</dd>
</dl>
