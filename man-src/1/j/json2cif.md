---
title: "json2cif(1)"
name: "json2cif"
section: "1"
letter: "j"
url: "/docs/linux/man/1-json2cif/"
description: "json2cif – parse JSON CIF and print out CIF."
---

<p>json2cif – parse JSON CIF and print out CIF.</p>
 <h2>SYNOPSIS</h2>
<pre><code>json2cif [options] input.cif [input2.cif ...]</code></pre><h2>DESCRIPTION</h2>
<p>Parse JSON CIF and print out CIF.</p>
 <h2>OPTIONS</h2>
<p>--exclude-misspelled-tags <br/> Remove tags that were not present in the recognised tag <br/> list.</p>
<p>--dont-exclude-misspelled-tags,</p>
<p>--no-exclude-misspelled-tags <br/> Disable the '--exclude-misspelled-tags' option.</p>

<p>--retain-tag-order <br/> Print tags in the same order they appeared in the <br/> original file.</p>
<p>--dont-retain-tag-order <br/> Disregard original tag order while printing the tags <br/> (default).</p>

<p>--preserve-loop-order <br/> Print loops in the same order they appeared in the <br/> original file.</p>
<p>--use-internal-loop-order <br/> Disregard original loop order while printing the tags <br/> (default).</p>

<p>--folding-width 76 <br/> Specify the length of the longest unfolded line <br/> (default: 76).</p>

<p>--fold-long-fields <br/> Fold fields, longer than folding width.</p>
<p>--dont-fold-long-fields <br/> Do not fold fields (default).</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report json2cif bugs using e-mail: cod-bugs@ibt.lt</p>
