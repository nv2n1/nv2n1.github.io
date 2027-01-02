---
title: "gram-ga.pl(1)"
name: "gram-ga-pl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gram-ga-pl/"
description: "gram-ga.pl – Command-line interface to An Gramadóir"
---

<p>gram-ga.pl – Command-line interface to An Gramadóir</p> <h2>SYNOPSIS</h2>
<pre><code>gram-ga.pl [options] [FILE...]</code></pre><h2>DESCRIPTION</h2>
<p>This script checks the grammar of Irish language input <i>FILE</i>s (or standard input if no files are named). The default behavior is to write a summary of possible errors to standard output.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--all</b>, <b>--iomlan</b></dt> 
<dd>report all errors (i.e. do not use ~/.neamhshuim)</dd> 
<dt><b>-f</b>, <b>--incode</b>, <b>--ionchod</b>=<i>ENC</i></dt> 
<dd>specify the character encoding of the text to be checked</dd> 
<dt><b>-t</b>, <b>--outcode</b>, <b>--aschod</b>=<i>ENC</i></dt> 
<dd>specify the character encoding for output</dd> 
<dt><b>--interface</b>, <b>--comheadan</b>=xx</dt> 
<dd>choose the language for error messages</dd> 
<dt><b>--color</b>, <b>--colour</b>, <b>--dath</b>=<i>COLOR</i></dt> 
<dd>specify the color to use for highlighting errors</dd> 
<dt><b>-l</b>, <b>--list</b>, <b>--litriu</b></dt> 
<dd>write misspelled words to standard output</dd> 
<dt><b>--moltai</b>, <b>--aspell</b></dt> 
<dd>suggest corrections for misspellings</dd> 
<dt><b>-o</b>, <b>--output</b>, <b>--aschur</b>=<i>FILE</i></dt> 
<dd>write output to <i>FILE</i></dd> 
<dt><b>-h</b>, <b>--cabhair</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-v</b>, <b>--leagan</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd> 
<dt><b>--api</b></dt> 
<dd>output a simple XML format for use with other applications</dd> 
<dt><b>--html</b></dt> 
<dd>produce HTML output for viewing in a web browser</dd> 
<dt><b>--no-unigram</b></dt> 
<dd>do not resolve ambiguous parts of speech by frequency</dd> 
<dt><b>--xml</b></dt> 
<dd>write tagged XML stream to standard output, for debugging</dd>
</dl> <h2>FILES</h2>
<p>If there are words you wish to be ignored by the grammar checker (proper names, etc.) you can place them in a file called <i>.neamhshuim</i> in your home directory, one word per line.</p> <h2>REQUIRES</h2>
<p>Perl 5.8, Lingua::GA::Gramadoir</p> <h2>SEE ALSO</h2>
<ul> <li>&lt;http://borel.slu.edu/gramadoir/&gt;</li> <li>Lingua::GA::Gramadoir</li> <li><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</li>
</ul> <h2>AUTHOR</h2>
<p>Kevin P. Scannell, &lt;kscanne@gmail.com&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2004, 2005, 2007 Kevin P. Scannell</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.2 or, at your option, any later version of Perl 5 you may have available.</p>
