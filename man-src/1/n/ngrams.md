---
title: "ngrams(1)"
name: "ngrams"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ngrams/"
description: "ngrams – Compute the ngram frequencies and produce tables to the stdout."
---

<p>ngrams – Compute the ngram frequencies and produce tables to the stdout.</p> <h2>SYNOPIS</h2>
<pre>  ngram [--version] [--help] [--n=3] [--normalize] [--type=TYPE]
        [--orderby=ORD] [--onlyfirst=N] [input files]
</pre> <h2>DESCRIPTION</h2>
<p>This script produces n-grams tables of the input files to the standard output.</p>
<p>Options:</p>
<dl> 
<dt>--normalize</dt> 
<dd>Prints normalized n-gram frequencies; i.e., the n-gram counts divided by the total number of n-grams of the same size.</dd> 
<dt>--onlyfirst=NUMBER</dt> 
<dd>Prints only the first NUMBER n-grams for each n. See Text::Ngrams module.</dd> 
<dt>--limit=NUMBER</dt> 
<dd>Limit the total number of distinct n-grams (for efficiency reasons, the counts may not be correct at the end).</dd> 
<dt>--version</dt> 
<dd>Prints version.</dd> 
<dt>--help</dt> 
<dd>Prints help.</dd> 
<dt>--n=NUMBER</dt> 
<dd>N-gram size, produces 3-grams by default.</dd> 
<dt>--orderby=frequency|ngram</dt> 
<dd>The n-gram order. See Text::Ngrams module.</dd> 
<dt>--type=character|byte|word|utf8</dt> 
<dd>Type of n-grams produces. See Text::Ngrams module.</dd>
</dl> <h2>PREREQUISITES</h2>
<p>Text::Ngrams, Getopt::Long</p> <h2>SCRIPT CATEGORIES</h2>
<p>Text::Statistics</p> <h2>README</h2>
<p>N-gram analysis for various kinds of n-grams (character, words, bytes, utf8, and user-defined). Based on Text::Ngrams module.</p> <h2>SEE ALSO</h2>
<p>Text::Ngrams module.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2017 Vlado Keselj <i>http://web.cs.dal.ca/~vlado</i></p>
<p>This module is provided &quot;as is&quot; without expressed or implied warranty. This is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The latest version can be found at <i>http://web.cs.dal.ca/~vlado/srcperl/</i>.</p>
