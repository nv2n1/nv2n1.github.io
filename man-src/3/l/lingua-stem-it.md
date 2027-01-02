---
title: "Lingua::Stem::It(3)"
name: "lingua-stem-it"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lingua-stem-it/"
description: "Lingua::Stem::It – Porter's stemming algorithm for Italian"
---

<p>Lingua::Stem::It – Porter's stemming algorithm for Italian</p> <h2>SYNOPSIS</h2>
<pre><code>    use Lingua::Stem::It;
    my $stems = Lingua::Stem::It::stem({ -words =&gt; $word_list_reference,
                                         -locale =&gt; 'it',
                                         -exceptions =&gt; $exceptions_hash,
                                      });
    
    my $stem = Lingua::Stem::It::stem_word( $word );</code></pre><h2>DESCRIPTION</h2>
<p>This module applies the Porter Stemming Algorithm to its parameters, returning the stemmed words.</p>
<p>The algorithm is implemented exactly (I hope :-) as described in:</p>

<pre>    http://snowball.tartarus.org/algorithms/italian/stemmer.html
</pre>
<p>The code is carefully crafted to work in conjunction with the Lingua::Stem module by Benjamin Franz, from which I've also borrowed some functionalities (caching and exception list).</p> <h2>METHODS</h2>
<dl> 
<dt>stem({ -words =&gt; \@words, -locale =&gt; 'it', -exceptions =&gt; \%exceptions });</dt> 
<dd>Stems a list of passed words. Returns an anonymous list reference to the stemmed words. <p>Example:</p>  <pre>  my $stemmed_words = Lingua::Stem::It::stem({ -words =&gt; \@words,
                                               -locale =&gt; 'it',
                                               -exceptions =&gt; \%exceptions,
                          });
    </pre> </dd> 
<dt>stem_word( $word );</dt> 
<dd>Stems a single word and returns the stem directly. <p>Example:</p>  <pre>  my $stem = Lingua::Stem::It::stem_word( $word );
    </pre> </dd> 
<dt>stem_caching({ -level =&gt; 0|1|2 });</dt> 
<dd>Sets the level of stem caching. <p>'0' means 'no caching'. This is the default level.</p> <p>'1' means 'cache per run'. This caches stemming results during a single <br/> call to 'stem'.</p> <p>'2' means 'cache indefinitely'. This caches stemming results until <br/> either the process exits or the 'clear_stem_cache' method is called.</p> </dd> 
<dt>clear_stem_cache;</dt> 
<dd>Clears the cache of stemmed words</dd>
</dl> <h3>EXPORT</h3>
<p>None by default.</p> <h2>AUTHOR</h2>
<p>Aldo Calpini, dada@perl.it</p> <h2>SEE ALSO</h2>
<pre> Lingua::Stem
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c) Aldo Calpini, dada@perl.it. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
