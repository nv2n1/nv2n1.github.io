---
title: "Lingua::Stem::Sv(3)"
name: "lingua-stem-sv"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lingua-stem-sv/"
description: "Lingua::Stem::Sv – Stemming algorithm for Swedish"
---

<p>Lingua::Stem::Sv – Stemming algorithm for Swedish</p> <h2>SYNOPSIS</h2>
<pre><code>    use Lingua::Stem::Sv;
    my $stems   = Lingua::Stem::Sv::stem({ -words =&gt; $word_list_reference,
                                          -locale =&gt; 'sv',
                                      -exceptions =&gt; $exceptions_hash,
                                     });</code></pre><h2>DESCRIPTION</h2>
<p>This routine applies a stemming slgorithm to a passed anon array of Swedish words, returning the stemmed words as an anon array.</p>
<p>It is a 'convienence' wrapper for 'Lingua::Stem::Snowball::Se' that provides a standardized interface and caching.</p> <h2>CHANGES</h2>
<p>2.31 2020.09.26 - Fix for Latin1/UTF8 issue in documentation</p>
<p>2.30 2020.06.20 - Version renumbering for module consistency</p>
<p>1.01 2003.09.28 - Documentation fix</p>
<p>1.00 2003.04.05 - Initial release</p> <h2>METHODS</h2>
<dl> 
<dt>stem({ -words =&gt; \@words, -locale =&gt; 'sv', -exceptions =&gt; \%exceptions });</dt> 
<dd>Stems a list of passed words using the rules of Swedish. Returns an anonymous array reference to the stemmed words. <p>Example:</p>  <pre>  my $stemmed_words = Lingua::Stem::Sv::stem({ -words =&gt; \@words,
                                              -locale =&gt; 'sv',
                                          -exceptions =&gt; \%exceptions,
                          });
    </pre> </dd> 
<dt>stem_caching({ -level =&gt; 0|1|2 });</dt> 
<dd>Sets the level of stem caching. <p>'0' means 'no caching'. This is the default level.</p> <p>'1' means 'cache per run'. This caches stemming results during a single <br/> call to 'stem'.</p> <p>'2' means 'cache indefinitely'. This caches stemming results until <br/> either the process exits or the 'clear_stem_cache' method is called.</p> </dd> 
<dt>clear_stem_cache;</dt> 
<dd>Clears the cache of stemmed words</dd>
</dl> <h2>NOTES</h2>
<p>This code is a wrapper around Lingua::Stem::Snowball::Sv written by Ask Solem Hoel, &lt;ask@unixmonks.net&gt;</p> <h2>SEE ALSO</h2>
<pre> Lingua::Stem Lingua::Stem::Snowball::Sv
</pre> <h2>AUTHOR</h2>
<pre>  Integration in Lingua::Stem by Jerilyn Franz
</pre> <h2>COPYRIGHT</h2>
<p>Jerilyn Franz</p>
