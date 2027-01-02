---
title: "text2table(1)"
name: "text2table"
section: "1"
letter: "t"
url: "/docs/linux/man/1-text2table/"
description: "text2table – flat text conversion to OpenDocument spreadsheet"
---

<p>text2table – flat text conversion to OpenDocument spreadsheet</p> <h2>SYNOPSIS</h2>
<pre><code>text2table sourcefile.csv mycalc.ods 32 20</code></pre><h2>DESCRIPTION</h2>
<p>Creates an ODF spreadsheet file and populate its first sheet from a delimited text file. Each line of the source file produces a row in the target table. In the line, the field separator is &quot;;&quot;.</p>
<p>The target file is created. Any existing file with the same name is replaced.</p>
<p>The two last arguments are the length (lines) and the width (columns) of the target table.</p>
<p>The input values are processed as text values.</p>
