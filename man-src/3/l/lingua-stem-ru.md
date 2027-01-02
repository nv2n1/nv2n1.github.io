---
title: "Lingua::Stem::Ru(3)"
name: "lingua-stem-ru"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lingua-stem-ru/"
description: "Lingua::Stem::Ru – Porter's stemming algorithm for Russian (KOI8-R only)"
---

<p>Lingua::Stem::Ru – Porter's stemming algorithm for Russian (KOI8-R only)</p> <h2>SYNOPSIS</h2>
<pre><code>    use Lingua::Stem::Ru;
    my $stems = Lingua::Stem::Ru::stem({ -words =&gt; $word_list_reference,
                                         -locale =&gt; 'ru',
                                         -exceptions =&gt; $exceptions_hash,
                                      });
    my $stem = Lingua::Stem::Ru::stem_word( $word );</code></pre><h2>DESCRIPTION</h2>
<p>This module applies the Porter Stemming Algorithm to its parameters, returning the stemmed words.</p>
<p>The algorithm is implemented exactly as described in:</p>

<pre>    http://snowball.tartarus.org/algorithms/russian/stemmer.html
</pre>
<p>The code is carefully crafted to work in conjunction with the Lingua::Stem module by Benjamin Franz. This stemmer is also based on the work of Aldo Capini, see Lingua::Stem::It.</p> <h2>METHODS</h2>
<dl> 
<dt>stem({ -words =&gt; \@words, -locale =&gt; 'ru', -exceptions =&gt; \%exceptions });</dt> 
<dd>Stems a list of passed words. Returns an anonymous list reference to the stemmed words. <p>Example:</p>  <pre>  my $stemmed_words = Lingua::Stem::Ru::stem({ -words =&gt; \@words,
                                              -locale =&gt; 'ru',
                                          -exceptions =&gt; \%exceptions,
                          });
    </pre> </dd> 
<dt>stem_word( $word );</dt> 
<dd>Stems a single word and returns the stem directly. <p>Example:</p>  <pre>  my $stem = Lingua::Stem::Ru::stem_word( $word );
    </pre> </dd> 
<dt>stem_caching({ -level =&gt; 0|1|2 });</dt> 
<dd>Sets the level of stem caching. <p>'0' means 'no caching'. This is the default level.</p> <p>'1' means 'cache per run'. This caches stemming results during a single <br/> call to 'stem'.</p> <p>'2' means 'cache indefinitely'. This caches stemming results until <br/> either the process exits or the 'clear_stem_cache' method is called.</p> </dd> 
<dt>clear_stem_cache;</dt> 
<dd>Clears the cache of stemmed words</dd>
</dl> <h3>EXPORT</h3>
<p>None by default.</p> <h2>AUTHOR</h2>
<p>Aleksandr Guidrevitch &lt;pillgrim@mail.ru&gt;</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilb/Lingua-Stem-Ru&gt;</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Lingua::Stem</dt> 
<dd>provides an interface for some other pure Perl stemmers available on CPAN, including Lingua::Stem::Ru</dd> 
<dt>Lingua::Stem::Snowball</dt> 
 
<dt>Lingua::Stem::Any</dt> 

</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2003 by Aldo Calpini &lt;dada@perl.it&gt;</p>
<p>Copyright (C) 2004 by Aleksandr Guidrevitch &lt;pillgrim@mail.ru&gt;</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
