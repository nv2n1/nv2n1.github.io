---
title: "Lingua::Stem::En(3)"
name: "lingua-stem-en"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lingua-stem-en/"
description: "Lingua::Stem::En – Porter's stemming algorithm for 'generic' English"
---

<p>Lingua::Stem::En – Porter's stemming algorithm for 'generic' English</p> <h2>SYNOPSIS</h2>
<pre><code>    use Lingua::Stem::En;
    my $stems   = Lingua::Stem::En::stem({ -words =&gt; $word_list_reference,
                                        -locale =&gt; 'en',
                                    -exceptions =&gt; $exceptions_hash,
                                     });</code></pre><h2>DESCRIPTION</h2>
<p>This routine applies the Porter Stemming Algorithm to its parameters, returning the stemmed words.</p>
<p>It is derived from the C program &quot;stemmer.c&quot; as found in freewais and elsewhere, which contains these notes:</p>

<pre>   Purpose:    Implementation of the Porter stemming algorithm documented 
               in: Porter, M.F., &quot;An Algorithm For Suffix Stripping,&quot; 
               Program 14 (3), July 1980, pp. 130-137.
   Provenance: Written by B. Frakes and C. Cox, 1986.
</pre>
<p>I have re-interpreted areas that use Frakes and Cox's &quot;WordSize&quot; function. My version may misbehave on short words starting with &quot;y&quot;, but I can't think of any examples.</p>
<p>The step numbers correspond to Frakes and Cox, and are probably in Porter's article (which I've not seen). Porter's algorithm still has rough spots (e.g current/currency, -ings words), which I've not attempted to cure, although I have added support for the British -ise suffix.</p> <h2>CHANGES</h2>
<pre> 1999.06.15 - Changed to '.pm' module, moved into Lingua::Stem namespace,
              optionalized the export of the 'stem' routine
              into the caller's namespace, added named parameters
 1999.06.24 - Switch core implementation of the Porter stemmer to
              the one written by Jim Richardson &lt;jimr@maths.usyd.edu.au&gt;
 2000.08.25 - 2.11 Added stemming cache
 2000.09.14 - 2.12 Fixed *major* :( implementation error of Porter's algorithm
              Error was entirely my fault - I completely forgot to include
              rule sets 2,3, and 4 starting with Lingua::Stem 0.30. 
              -- Jerilyn Franz
 2003.09.28 - 2.13 Corrected documentation error pointed out by Simon Cozens.
 2005.11.20 - 2.14 Changed rule declarations to conform to Perl style convention
              for 'private' subroutines. Changed Exporter invokation to more
              portable 'require' vice 'use'.
 2006.02.14 - 2.15 Added ability to pass word list by 'handle' for in-place stemming.
 2009.07.27 - 2.16 Documentation Fix
 2020.06.20 - 2.30 Version renumber for module consistency.
 2020.09.26 - 2.31 Fix for Latin1/UTF8 issue in documentation
</pre> <h2>METHODS</h2>
<dl> 
<dt>stem({ -words =&gt; \@words, -locale =&gt; 'en', -exceptions =&gt; \%exceptions });</dt> 
<dd>Stems a list of passed words using the rules of US English. Returns an anonymous array reference to the stemmed words. <p>Example:</p>  <pre>  my @words         = ( 'wordy', 'another' );
  my $stemmed_words = Lingua::Stem::En::stem({ -words =&gt; \@words,
                                              -locale =&gt; 'en',
                                          -exceptions =&gt; \%exceptions,
                          });
    </pre> <p>If the first element of @words is a list reference, then the stemming is performed 'in place' on that list (modifying the passed list directly instead of copying it to a new array).</p> <p>This is only useful if you do not need to keep the original list. If you <b>do</b> need to keep the original list, use the normal semantic of having 'stem' return a new list instead - that is faster than making your own copy <b>and</b> using the 'in place' semantics since the primary difference between 'in place' and 'by value' stemming is the creation of a copy of the original list. If you <b>don't</b> need the original list, then the 'in place' stemming is about 60% faster.</p> <p>Example of 'in place' stemming:</p>  <pre>  my $words         = [ 'wordy', 'another' ];
  my $stemmed_words = Lingua::Stem::En::stem({ -words =&gt; [$words],
                          -locale =&gt; 'en',
                      -exceptions =&gt; \%exceptions,
                      });
    </pre> <p>The 'in place' mode returns a reference to the original list with the words stemmed.</p> </dd> 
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
