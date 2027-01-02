---
title: "Lingua::Stem::Fr(3)"
name: "lingua-stem-fr"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lingua-stem-fr/"
description: "Lingua::Stem::Fr – Perl French Stemming"
---

<p>Lingua::Stem::Fr – Perl French Stemming</p> <h2>SYNOPSIS</h2>
<pre><code>    use Lingua::Stem::Fr;
    my $stems = Lingua::Stem::Fr::stem({ -words =&gt; $word_list_reference,
                                         -locale =&gt; 'fr',
                                         -exceptions =&gt; $exceptions_hash,
                                      });
    my $stem = Lingua::Stem::Fr::stem_word( $word );</code></pre><h2>DESCRIPTION</h2>
<p>This module use the a modified version of the Porter Stemming Algorithm to return a stemmed words.</p>
<p>The algorithm is implemented as described in:</p>
<p>http://snowball.tartarus.org/french/stemmer.html</p>
<p>with some improvement.</p>
<p>The code is carefully crafted to work in conjunction with the Lingua::Stem module by Benjamin Franz. This french version is based too, on the work of Aldo Calpini (Italian Version)</p> <h2>METHODS</h2>
<dl> 
<dt>stem({ -words =&gt; \@words, -locale =&gt; 'fr', -exceptions =&gt; \%exceptions }); Stems a list of passed words. Returns an anonymous list reference to the stemmed words.</dt> 
<dd>Example:  <pre>    my $stemmed_words = Lingua::Stem::Fr::stem({ -words =&gt; \@words,
                                                 -locale =&gt; 'fr',
                                                 -exceptions =&gt; \%exceptions,
                                              });
    </pre> </dd> 
<dt>stem_word( $word );</dt> 
<dd>Stems a single word and returns the stem directly. <p>Example:</p>  <pre>    my $stem = Lingua::Stem::Fr::stem_word( $word );
    </pre> </dd> 
<dt>stem_caching({ -level =&gt; 0|1|2 });</dt> 
<dd>Sets the level of stem caching. <p>'0' means 'no caching'. This is the default level.</p> <p>'1' means 'cache per run'. This caches stemming results during a single <br/> call to 'stem'.</p> <p>'2' means 'cache indefinitely'. This caches stemming results until <br/> either the process exits or the 'clear_stem_cache' method is called.</p> </dd> 
<dt>clear_stem_cache;</dt> 
<dd>Clears the cache of stemmed words</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt>0.01</dt> 
<dd>Original version; created by h2xs 1.23 with options  <pre>  -ACX
        -n
        Lingua::Stem::Fr
    </pre> </dd> 
<dt>0.02</dt> 
<dd>Minor change in documentation and disable of limitation to perl 5.8.3+</dd>
</dl> <h2>SEE ALSO</h2>
<p>You can see the French stemming algorithm from Mr Porter here :</p>
<p>http://snowball.tartarus.org/french/stemmer.html</p>
<p>Another French stemming tool in Perl (French page) :</p>
<p>http://www.univ-nancy2.fr/pers/namer/Telecharger_Flemm.html</p> <h2>AUTHOR</h2>
<p>Sébastien Darribere-Pleyt, &lt;sebastien.darribere@lefute.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2003 by Aldo Calpini &lt;dada@perl.it&gt;</p>
<p>Copyright (C) 2004 by Sébastien Darribere-Pleyt &lt;sebastien.darribere@lefute.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.3 or, at your option, any later version of Perl 5 you may have available.</p>
