---
title: "cdist-type__block(7)"
name: "cdist-type__block"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__block/"
description: "cdist-type__block – Manage blocks of text in files"
---

<p>cdist-type__block – Manage blocks of text in files</p> <h2>DESCRIPTION</h2>
<p>Manage a block of text in an existing file. The block is identified using the prefix and suffix parameters. Everything between prefix and suffix is considered to be a managed block of text.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>text</b></dt> 
<dd>the text to manage. If text is '-' (dash), take what was written to stdin as the text.</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>file</b></dt> 
<dd>the file in which to manage the text block. Defaults to object_id.</dd> 
<dt><b>prefix</b></dt> 
<dd>the prefix to add before the text. Defaults to #cdist:__block/$__object_id</dd> 
<dt><b>suffix</b></dt> 
<dd>the suffix to add after the text. Defaults to #/cdist:__block/$__object_id</dd> 
<dt><b>state</b></dt> 
<dd>'present' or 'absent', defaults to 'present'</dd>
</dl><h2>MESSAGES</h2> <dl> 
<dt><b>add</b></dt> 
<dd>block was added</dd> 
<dt><b>update</b></dt> 
<dd>block was updated/changed</dd> 
<dt><b>remove</b></dt> 
<dd>block was removed</dd>
</dl><h2>EXAMPLES</h2> 
<pre># text from argument
__block /path/to/file \
   --prefix '#start' \
   --suffix '#end' \
   --text 'some\nblock of\ntext'
# text from stdin
__block some-id \
   --file /path/to/file \
   --text - &lt;&lt; DONE
here some block
of text
DONE
</pre>
<h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2013 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
