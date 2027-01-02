---
title: "transform-fdt(1)"
name: "transform-fdt"
section: "1"
letter: "t"
url: "/docs/linux/man/1-transform-fdt/"
description: "transform-fdt – transform .fdt files to new file format"
---

<p>transform-fdt – transform .fdt files to new file format</p> <h2>SYNOPSIS</h2>
<pre><code>        transform-fdt *.fdt</code></pre><h2>DESCRIPTION</h2>
<p>We are going to change the file format slightly for .fdt files. This script will take files of the old format and rewrite them using the new format. Old files will be renamed to have a &quot;.BAK&quot; extension.</p>
<p>Running this script multiple times against the same file should cause an error.</p>
<p>NOTE: The file format has not changed yet, so you should not run this. It is for testing purposes for core developers only at this point.</p>
