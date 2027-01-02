---
title: "cif_split_primitive(1)"
name: "cif_split_primitive"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_split_primitive/"
description: "cif_split_primitive – split CIF files into separate files with one data_ section each. This is a very naive and primitive version of the splitter, which expects each data_... section to start on a new line. It may..."
---

<p>cif_split_primitive – split CIF files into separate files with one data_ section each. This is a very naive and primitive version of the splitter, which expects each data_... section to start on a new line. It may fail on some CIF files that do not follow such convention. For splitting of any correctly formatted CIF files, one must do full CIF parsing using CIF grammar and tokenisation of the file.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_split_primitive --options input1.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Split CIF files into separate files with one data_ section each.</p>
<p>This is a very naive and primitive version of the splitter, which expects each data_... section to start on a new line. It may fail on some CIF files that do not follow such convention. For splitting of any correctly formatted CIF files, one must do full CIF parsing using CIF grammar and tokenisation of the file.</p>
 <h2>OPTIONS</h2>
<p>-o, --output-dir out/ <br/> Put all split files into the directory out/ <br/> (default: './').</p>
<p>-v, --verbose <br/> Print names of the generated files to STDERR.</p>
<p>-q, --quiet <br/> Do not print file names to STDERR.</p>
<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_split_primitive bugs using e-mail: cod-bugs@ibt.lt</p>
