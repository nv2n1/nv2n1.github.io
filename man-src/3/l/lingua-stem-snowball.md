---
title: "Lingua::Stem::Snowball(3)"
name: "lingua-stem-snowball"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lingua-stem-snowball/"
description: "Lingua::Stem::Snowball – Perl interface to Snowball stemmers."
---

<p>Lingua::Stem::Snowball – Perl interface to Snowball stemmers.</p> <h2>SYNOPSIS</h2>
<pre><code>    my @words = qw( horse hooves );
    # OO interface:
    my $stemmer = Lingua::Stem::Snowball-&gt;new( lang =&gt; 'en' );
    $stemmer-&gt;stem_in_place( \@words ); # qw( hors hoov )
    # Functional interface:
    my @stems = stem( 'en', \@words );</code></pre><h2>DESCRIPTION</h2>
<p>Stemming reduces related words to a common root form -- for instance, &quot;horse&quot;, &quot;horses&quot;, and &quot;horsing&quot; all become &quot;hors&quot;. Most commonly, stemming is deployed as part of a search application, allowing searches for a given term to match documents which contain other forms of that term.</p>
<p>This module is very similar to Lingua::Stem -- however, Lingua::Stem is pure Perl, while Lingua::Stem::Snowball is an XS module which provides a Perl interface to the C version of the Snowball stemmers. (&lt;http://snowball.tartarus.org&gt;).</p> <h3>Supported Languages</h3>
<p>The following stemmers are available (as of Lingua::Stem::Snowball 0.95):</p>

<pre>    |-----------------------------------------------------------|
    | Language   | ISO code | default encoding | also available |
    |-----------------------------------------------------------|
    | Danish     | da       | ISO-8859-1       | UTF-8          | 
    | Dutch      | nl       | ISO-8859-1       | UTF-8          | 
    | English    | en       | ISO-8859-1       | UTF-8          |
    | Finnish    | fi       | ISO-8859-1       | UTF-8          | 
    | French     | fr       | ISO-8859-1       | UTF-8          |
    | German     | de       | ISO-8859-1       | UTF-8          | 
    | Hungarian  | hu       | ISO-8859-1       | UTF-8          | 
    | Italian    | it       | ISO-8859-1       | UTF-8          | 
    | Norwegian  | no       | ISO-8859-1       | UTF-8          | 
    | Portuguese | pt       | ISO-8859-1       | UTF-8          | 
    | Romanian   | ro       | ISO-8859-2       | UTF-8          | 
    | Russian    | ru       | KOI8-R           | UTF-8          | 
    | Spanish    | es       | ISO-8859-1       | UTF-8          | 
    | Swedish    | sv       | ISO-8859-1       | UTF-8          | 
    | Turkish    | tr       | UTF-8            |                | 
    |-----------------------------------------------------------|
</pre> <h3>Benchmarks</h3>
<p>Here is a comparison of Lingua::Stem::Snowball and Lingua::Stem, using The Works of Edgar Allen Poe, volumes 1-5 (via Project Gutenberg) as source material. It was produced on a 3.2GHz Pentium 4 running FreeBSD 5.3 and Perl 5.8.7. (The benchmarking script is included in this distribution: devel/benchmark_stemmers.plx.)</p>

<pre>    |--------------------------------------------------------------------|
    | total words: 454285 | unique words: 22748                          |
    |--------------------------------------------------------------------|
    | module                        | config        | avg secs | rate    |
    |--------------------------------------------------------------------|
    | Lingua::Stem 0.81             | no cache      | 2.029    | 223881  |
    | Lingua::Stem 0.81             | cache level 2 | 1.280    | 355025  |
    | Lingua::Stem::Snowball 0.94   | stem          | 1.426    | 318636  |
    | Lingua::Stem::Snowball 0.94   | stem_in_place | 0.641    | 708495  |
    |--------------------------------------------------------------------|
</pre> <h2>METHODS / FUNCTIONS</h2> <h3>new</h3>
<pre>    my $stemmer = Lingua::Stem::Snowball-&gt;new(
        lang     =&gt; 'es', 
        encoding =&gt; 'UTF-8',
    );
    die $@ if $@;
</pre>
<p>Create a Lingua::Stem::Snowball object. <b>new()</b> accepts the following hash style parameters:</p>
<ul> <li><b>lang</b>: An ISO code taken from the table of supported languages, above.</li> <li><b>encoding</b>: A supported character encoding.</li>
</ul>
<p>Be careful with the values you supply to <b>new()</b>. If &quot;lang&quot; is invalid, Lingua::Stem::Snowball does not throw an exception, but instead sets $@. Also, if you supply an invalid combination of values for &quot;lang&quot; and &quot;encoding&quot;, Lingua::Stem::Snowball will not warn you, but the behavior will change: <b>stem()</b> will always return undef, and <b>stem_in_place()</b> will be a no-op.</p> <h3>stem</h3>
<pre>    @stemmed = $stemmer-&gt;stem( WORDS, [IS_STEMMED] );
    @stemmed = stem( ISO_CODE, WORDS, [LOCALE], [IS_STEMMED] );
</pre>
<p>Return lowercased and stemmed output. WORDS may be either an array of words or a single scalar word.</p>
<p>In a scalar context, <b>stem()</b> returns the first item in the array of stems:</p>

<pre>    $stem       = $stemmer-&gt;stem($word);
    $first_stem = $stemmer-&gt;stem(\@words); # probably wrong
</pre>
<p>LOCALE has no effect; it is only there as a placeholder for backwards compatibility (see Changes). IS_STEMMED must be a reference to a scalar; if it is supplied, it will be set to 1 if the output differs from the input in some way, 0 otherwise.</p> <h3>stem_in_place</h3>
<pre>    $stemmer-&gt;stem_in_place(\@words);
</pre>
<p>This is a high-performance, streamlined version of <b>stem()</b> (in fact, <b>stem()</b> calls <b>stem_in_place()</b> internally). It has no return value, instead modifying each item in an existing array of words. The words must already be in lower case.</p> <h3>lang</h3>
<pre>    my $lang = $stemmer-&gt;lang;
    $stemmer-&gt;lang($iso_language_code);
</pre>
<p>Accessor/mutator for the lang parameter. If there is no stemmer for the supplied ISO code, the language is not changed (but $@ is set).</p> <h3>encoding</h3>
<pre>    my $encoding = $stemmer-&gt;encoding;
    $stemmer-&gt;encoding($encoding);
</pre>
<p>Accessor/mutator for the encoding parameter.</p> <h3>stemmers</h3>
<pre>    my @iso_codes = stemmers();
    my @iso_codes = $stemmer-&gt;stemmers();
</pre>
<p>Returns a list of all valid language codes.</p> <h2>REQUESTS &amp; BUGS</h2>
<p>Please report any requests, suggestions or bugs via the RT bug-tracking system at http://rt.cpan.org/ or email to bug-Lingua-Stem-Snowball@rt.cpan.org.</p>
<p>http://rt.cpan.org/NoAuth/Bugs.html?Dist=Lingua-Stem-Snowball is the RT queue for Lingua::Stem::Snowball. Please check to see if your bug has already been reported.</p> <h2>AUTHORS</h2>
<p>Lingua::Stem::Snowball was originally developed to provide access to stemming algorithms for the OpenFTS (full text search engine) project (&lt;http://openfts.sourceforge.net&gt;), by Oleg Bartunov, &lt;oleg at sai dot msu dot su&gt; and Teodor Sigaev, &lt;teodor at stack dot net&gt;.</p>
<p>Currently maintained by Marvin Humphrey &lt;marvin at rectangular dot com&gt;. Previously maintained by Fabien Potencier &lt;fabpot at cpan dot org&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Perl bindings copyright 2004-2008 by Marvin Humphrey, Fabien Potencier, Oleg Bartunov and Teodor Sigaev.</p>
<p>This software may be freely copied and distributed under the same terms and conditions as Perl.</p>
<p>Snowball files and stemmers are covered by the BSD license.</p> <h2>SEE ALSO</h2>
<p>&lt;http://snowball.tartarus.org&gt;, Lingua::Stem.</p>
