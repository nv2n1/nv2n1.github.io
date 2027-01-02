---
title: "dic2markdown(1)"
name: "dic2markdown"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dic2markdown/"
description: "dic2markdown – generate textual descriptions for DDLm dictionaries."
---

<p>dic2markdown – generate textual descriptions for DDLm dictionaries.</p>
 <h2>SYNOPSIS</h2>
<pre><code>dic2markdown --options input1.dic input*.dic</code></pre><h2>DESCRIPTION</h2>
<p>Generate textual descriptions for DDLm dictionaries.</p>
 <h2>OPTIONS</h2>
<p>--use-perl-parser <br/> Use Perl parser for CIF parsing.</p>
<p>--use-c-parser <br/> Use Perl &amp; C parser for CIF parsing (default).</p>

<p>--append-head-text <br/> Read Markdown text from a file and append it to <br/> the dictionary overview text, just before <br/> enumerating the categories in the dictionary.</p>

<p>--add-anchors <br/> Add HTML anchors for headings (default).</p>
<p>--no-add-anchors</p>
<p>--dont-add-anchors <br/> Do not add HTML anchors for headings.</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report dic2markdown bugs using e-mail: cod-bugs@ibt.lt</p>
