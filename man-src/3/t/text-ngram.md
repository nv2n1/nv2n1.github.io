---
title: "Text::Ngram(3)"
name: "text-ngram"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-ngram/"
description: "Text::Ngram – Ngram analysis of text"
---

<p>Text::Ngram – Ngram analysis of text</p> <h2>SYNOPSIS</h2>
<pre><code>  use Text::Ngram qw(ngram_counts add_to_counts);
  my $text   = "abcdefghijklmnop";
  my $hash_r = ngram_counts($text, 3); # Window size = 3
  # $hash_r =&gt; { abc =&gt; 1, bcd =&gt; 1, ... }
  add_to_counts($more_text, 3, $hash_r);</code></pre><h2>DESCRIPTION</h2>
<p>n-Gram analysis is a field in textual analysis which uses sliding window character sequences in order to aid topic analysis, language determination and so on. The n-gram spectrum of a document can be used to compare and filter documents in multiple languages, prepare word prediction networks, and perform spelling correction.</p>
<p>The neat thing about n-grams, though, is that they're really easy to determine. For n=3, for instance, we compute the n-gram counts like so:</p>

<pre>    the cat sat on the mat
    ---                     $counts{&quot;the&quot;}++;
     ---                    $counts{&quot;he &quot;}++;
      ---                   $counts{&quot;e c&quot;}++;
       ...
</pre>
<p>This module provides an efficient XS-based implementation of n-gram spectrum analysis.</p>
<p>There are two functions which can be imported:</p> <h3>ngram_counts</h3>
<p>This first function returns a hash reference with the n-gram histogram of the text for the given window size. The default window size is 5.</p>

<pre>    $href = ngram_counts(\%config, $text, $window_size);
</pre>
<p>As of version 0.14, the %config may instead be passed in as named arguments:</p>

<pre>    $href = ngram_counts($text, $window_size, %config);
</pre>
<p>The only necessary parameter is $text.</p>
<p>The possible value for %config are:</p>
<p><i>flankbreaks</i></p>
<p>If set to 1 (default), breaks are flanked by spaces; if set to 0, they're not. Breaks are punctuation and other non-alphabetic characters, which, unless you use &quot;punctuation =&gt; 0&quot; in your configuration, do not make it into the returned hash.</p>
<p>Here's an example, supposing you're using the default value for punctuation (1):</p>

<pre>  my $text = &quot;Hello, world&quot;;
  my $hash = ngram_counts($text, 5);
</pre>
<p>That produces the following ngrams:</p>

<pre>  {
    'Hello' =&gt; 1,
    'ello ' =&gt; 1,
    ' worl' =&gt; 1,
    'world' =&gt; 1,
  }
</pre>
<p>On the other hand, this:</p>

<pre>  my $text = &quot;Hello, world&quot;;
  my $hash = ngram_counts({flankbreaks =&gt; 0}, $text, 5);
</pre>
<p>Produces the following ngrams:</p>

<pre>  {
    'Hello' =&gt; 1,
    ' worl' =&gt; 1,
    'world' =&gt; 1,
  }
</pre>
<p><i>lowercase</i></p>
<p>If set to 0, casing is preserved. If set to 1, all letters are lowercased before counting ngrams. Default is 1.</p>

<pre>    # Get all ngrams of size 4 preserving case
    $href_p = ngram_counts( {lowercase =&gt; 0}, $text, 4 );
</pre>
<p><i>punctuation</i></p>
<p>If set to 0 (default), punctuation is removed before calculating the ngrams. Set to 1 to preserve it.</p>

<pre>    # Get all ngrams of size 2 preserving punctuation
    $href_p = ngram_counts( {punctuation =&gt; 1}, $text, 2 );
</pre>
<p><i>spaces</i></p>
<p>If set to 0 (default is 1), no ngrams containing spaces will be returned.</p>

<pre>   # Get all ngrams of size 3 that do not contain spaces
   $href = ngram_counts( {spaces =&gt; 0}, $text, 3);
</pre>
<p>If you're going to request both types of ngrams, than the best way to avoid calculating the same thing twice is probably this:</p>

<pre>    $href_with_spaces = ngram_counts($text[, $window]);
    $href_no_spaces = $href_with_spaces;
    for (keys %$href_no_spaces) { delete $href-&gt;{$_} if / / }
</pre> <h3>add_to_counts</h3>
<p>This incrementally adds to the supplied hash; if $window is zero or undefined, then the window size is computed from the hash keys.</p>

<pre>    add_to_counts($more_text, $window, $href)
</pre> <h2>TO DO</h2>
<dl> 
<dt>•</dt> 
<dd>Look further into the tests. Sort them and add more.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Cavnar, W. B. (1993). N-gram-based text filtering for TREC-2. In D. Harman (Ed.), <i>Proceedings of TREC-2: Text Retrieval Conference 2</i>. Washington, DC: National Bureau of Standards.</p>
<p>Shannon, C. E. (1951). Predication and entropy of printed English. <i>The Bell System Technical Journal, 30</i>. 50-64.</p>
<p>Ullmann, J. R. (1977). Binary n-gram technique for automatic correction of substitution, deletion, insert and reversal errors in words. <i>Computer Journal, 20</i>. 141-147.</p> <h2>AUTHOR</h2>
<p>Maintained by Alberto Simoes, &quot;ambs@cpan.org&quot;.</p>
<p>Previously maintained by Jose Castro, &quot;cog@cpan.org&quot;. Originally created by Simon Cozens, &quot;simon@cpan.org&quot;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2006 by Alberto Simoes</p>
<p>Copyright 2004 by Jose Castro</p>
<p>Copyright 2003 by Simon Cozens</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
