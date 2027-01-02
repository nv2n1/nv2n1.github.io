---
title: "Lingua::Stem::EnBroken(3)"
name: "lingua-stem-enbroken"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lingua-stem-enbroken/"
description: "Lingua::Stem::EnBroken – Porter's stemming algorithm for 'generic' English"
---

<p>Lingua::Stem::EnBroken – Porter's stemming algorithm for 'generic' English</p> <h2>SYNOPSIS</h2>
<pre><code>    use Lingua::Stem::EnBroken;
    my $stems   = Lingua::Stem::EnBroken::stem({ -words =&gt; $word_list_reference,
                                        -locale =&gt; 'en',
                                    -exceptions =&gt; $exceptions_hash,
                                     });</code></pre><h2>DESCRIPTION</h2>
<p>This routine MIS-applies the Porter Stemming Algorithm to its parameters, returning the stemmed words. It is an intentionally broken version of Lingua::Stem::En for people needing backwards compatibility with Lingua::Stem 0.30 and Lingua::Stem 0.40. Do not use it if you aren't one of those people.</p>
<p>It is derived from the C program &quot;stemmer.c&quot; as found in freewais and elsewhere, which contains these notes:</p>

<pre>   Purpose:    Implementation of the Porter stemming algorithm documented
               in: Porter, M.F., &quot;An Algorithm For Suffix Stripping,&quot;
               Program 14 (3), July 1980, pp. 130-137.
   Provenance: Written by B. Frakes and C. Cox, 1986.
</pre>
<p>I have re-interpreted areas that use Frakes and Cox's &quot;WordSize&quot; function. My version may misbehave on short words starting with &quot;y&quot;, but I can't think of any examples.</p>
<p>The step numbers correspond to Frakes and Cox, and are probably in Porter's article (which I've not seen). Porter's algorithm still has rough spots (e.g current/currency, -ings words), which I've not attempted to cure, although I have added support for the British -ise suffix.</p> <h2>CHANGES</h2>
<pre> 2003.09.28 -  Documentation fix
 2000.09.14 -  Forked from the Lingua::Stem::En.pm module to provide
               a backward compatibly broken version for people needing
               consistent behavior with 0.30 and 0.40 more than accurate
               stemming.
</pre> <h2>METHODS</h2>
<dl> 
<dt>stem({ -words =&gt; \@words, -locale =&gt; 'en', -exceptions =&gt; \%exceptions });</dt> 
<dd>Stems a list of passed words using the rules of US English. Returns an anonymous array reference to the stemmed words. <p>Example:</p>  <pre>  my $stemmed_words = Lingua::Stem::EnBroken::stem({ -words =&gt; \@words,
                                              -locale =&gt; 'en',
                                          -exceptions =&gt; \%exceptions,
                          });
    </pre> </dd> 
<dt>stem_caching({ -level =&gt; 0|1|2 });</dt> 
<dd>Sets the level of stem caching. <p>'0' means 'no caching'. This is the default level.</p> <p>'1' means 'cache per run'. This caches stemming results during a single <br/> call to 'stem'.</p> <p>'2' means 'cache indefinitely'. This caches stemming results until <br/> either the process exits or the 'clear_stem_cache' method is called.</p> </dd> 
<dt>clear_stem_cache;</dt> 
<dd>Clears the cache of stemmed words</dd>
</dl> <h2>NOTES</h2>
<p>This code is almost entirely derived from the Porter 2.1 module written by Jim Richardson.</p> <h2>SEE ALSO</h2>
<pre> Lingua::Stem
</pre> <h2>AUTHOR</h2>
<pre>  Jim Richardson, University of Sydney
  jimr@maths.usyd.edu.au or http://www.maths.usyd.edu.au:8000/jimr.html
  Integration in Lingua::Stem by
  Jerilyn Franz, FreeRun Technologies,
  &lt;cpan@jerilyn.info&gt;
</pre> <h2>COPYRIGHT</h2>
<p>Jim Richardson, University of Sydney Jerilyn Franz, FreeRun Technologies</p>
<p>This code is freely available under the same terms as Perl.</p>
