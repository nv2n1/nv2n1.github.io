---
title: "manicheck(1)"
name: "manicheck"
section: "1"
letter: "m"
url: "/docs/linux/man/1-manicheck/"
description: "manicheck – check manifest accuracy"
---

<p>manicheck – check manifest accuracy</p> <h2>SYNOPSIS</h2>
<pre><code>manicheck</code></pre><h2>DESCRIPTION</h2>
<p><i>Manicheck</i> compares the files listed in your MANIFEST.new (or MANIFEST if that file is not present) with the files within your distribution. It will report files listed in the manifest but not present or files missing from your manifest file.</p> <h2>FILES</h2>
<p><i>Manicheck</i> produces the following temporary files:</p>
<dl> 
<dt>check.expected</dt> 
<dd>lists filenames from manifest</dd> 
<dt>check.present</dt> 
<dd>lists all potential source files</dd>
</dl>
<p>If MANIFEST is not 100% accurate, the following files may be created:</p>
<dl> 
<dt>check.extra</dt> 
<dd>files not listed in manifest</dd> 
<dt>check.want</dt> 
<dd>files missing from manifest</dd>
</dl> <h2>AUTHOR</h2>
<p>Harlan Stenn &lt;harlan@mumps.pfcs.com&gt;</p> <h2>SEE ALSO</h2>
<p>manifake(1), makedist(1), manilist(1).</p>
