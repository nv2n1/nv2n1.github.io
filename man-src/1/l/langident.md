---
title: "langident(1)"
name: "langident"
section: "1"
letter: "l"
url: "/docs/linux/man/1-langident/"
description: "langident – identifies the language files are written in"
---

<p>langident – identifies the language files are written in</p> <h2>SYNOPSIS</h2>
<pre><code>  langident [OPTIONS] file1 [file2 ...]</code></pre><h2>DESCRIPTION</h2>
<p>Identifies the language files are written in using Perl module Lingua::Identify.</p> <h3>OPTIONS</h3> <h3>-a</h3>
<p>Show all results (not just the most probable language).</p> <h3>-c</h3>
<p>Show confidence level for most probable language (it will be the first value right after the most probable language).</p> <h3>-d</h3>
<p>Debug (development only).</p> <h3>-E ENCODING</h3>
<p>Select an input encoding. Defaults to UTF-8.</p>

<pre>  # use ISO-8859-1 (latin1)
  langident -E ISO-8859-1 file
</pre> <h3>-e METHODS</h3>
<p>Select the method(s) to use. There are three ways of doing this:</p>

<pre>  # simply using a method
  langident -e ngrams3 file
  # using several methods (separate them with a comma)
  langident -e prefixes3,suffixes3
  # using several methods and assign different weights to each of them
  langident -e smallwords=2,prefixes=1,ngrams3=1.3
</pre>
<p>The available methods are the following: <b>smallwords</b>, <b>prefixes1</b>, <b>prefixes2</b>, <b>prefixes3</b>, <b>prefixes4</b>, <b>suffixes1</b>, <b>suffixes2</b>, <b>suffixes3</b>, <b>suffixes4</b>, <b>ngrams1</b>, <b>ngrams2</b>, <b>ngrams3</b> and <b>ngrams4</b>.</p> <h3>-h</h3>
<p>Display help message and exit.</p> <h3>-l</h3>
<p>List all available languages and exit.</p> <h3>-m NUMBER</h3>
<p>Set maximum number of results (languages) to display (shows the N most probable languages, by descending order of probability).</p>
<p>Overrides the -a switch.</p> <h3>-o LANGUAGES</h3>
<p>Only work with specified languages.</p>

<pre>  # identify between Portuguese and English only
  langident -o pt,en *
</pre> <h3>-p</h3>
<p>Also show percentages.</p> <h3>-s SIZE</h3>
<p>Maximum size to examine.</p> <h3>-v</h3>
<p>Show version and exit.</p> <h2>EXAMPLES</h2>
<p>Use methods ngrams2 and ngrams1, assigning the double of importance to ngrams2 (-e switch); output will include the three most probable languages (-m switch) with its percentages (-p switch) and also the confidence level (-c switch) of the first result.</p>

<pre>  $ langident -e ngrams2=2,ngrams1 -c -p -m 3 README 
  README:en 65.7209505939491 7.8971987481393 ga 4.11905889385895 tr 4.08487011400505
  $
</pre> <h2>TO DO</h2>
<dl> 
<dt>•</dt> 
<dd>Add a switch to ignore HTML tags (and maybe other formats too)</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>Lingua::Identify</b>(3), <b>Text::ExtractWords</b>(3), <b>Text::Ngram</b>(3), <b>Text::Affixes</b>(3).</p>
<p>A linguist and/or a shrink.</p>
<p>The latest CVS version of &quot;Lingua::Identify&quot; (which includes <i>langident</i>) can be attained at http://natura.di.uminho.pt/natura/viewcvs.cgi/Lingua/Identify/</p>
<p>ISO 639 Language Codes, at http://www.w3.org/WAI/ER/IG/ert/iso639.htm</p> <h2>AUTHOR</h2>
<p>Jose Alves de Castro, &lt;cog@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2004 by Jose Alves de Castro</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
