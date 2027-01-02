---
title: "Text::Levenshtein::Damerau(3)"
name: "text-levenshtein-damerau"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-levenshtein-damerau/"
description: "Text::Levenshtein::Damerau – Damerau Levenshtein edit distance."
---

<p>Text::Levenshtein::Damerau – Damerau Levenshtein edit distance.</p> <h2>SYNOPSIS</h2>
<pre><code>        use Text::Levenshtein::Damerau;
        use warnings;
        use strict;
        my @targets = ('fuor','xr','fourrrr','fo');
        # Initialize Text::Levenshtein::Damerau object with text to compare against
        my $tld = Text::Levenshtein::Damerau-&gt;new('four');
        print $tld-&gt;dld($targets[0]);
        # prints 1
        my $tld = $tld-&gt;dld({ list =&gt; \@targets });
        print $tld-&gt;{'fuor'};
        # prints 1
        print $tld-&gt;dld_best_match({ list =&gt; \@targets });
        # prints fuor
        print $tld-&gt;dld_best_distance({ list =&gt; \@targets });
        # prints 1
        # or even more simply
        use Text::Levenshtein::Damerau qw/edistance/;
        use warnings;
        use strict;
        
        print edistance('Neil','Niel');
        # prints 1</code></pre><h2>DESCRIPTION</h2>
<p>Returns the true Damerau Levenshtein edit distance of strings with adjacent transpositions. Useful for fuzzy matching, DNA variation metrics, and fraud detection.</p>
<p>Defaults to using Pure Perl Text::Levenshtein::Damerau::PP, but has an XS addon Text::Levenshtein::Damerau::XS for massive speed imrovements. Works correctly with utf8 if backend supports it; known to work with &quot;Text::Levenshtein::Damerau::PP&quot; and &quot;Text::Levenshtein::Damerau::XS&quot;.</p>

<pre>        use utf8;
        my $tld = Text::Levenshtein::Damerau-&gt;new('ⓕⓞⓤⓡ');
        print $tld-&gt;dld('ⓕⓤⓞⓡ');
        # prints 1
</pre> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>Creates and returns a &quot;Text::Levenshtein::Damerau&quot; object. Takes a scalar with the text (source) you want to compare against.</p>

<pre>        my $tld = Text::Levenshtein::Damerau-&gt;new('Neil');
        # Creates a new Text::Levenshtein::Damerau object $tld
</pre> <h2>METHODS</h2> <h3>$tld-&gt;dld</h3>
<p><b>Scalar</b> Argument: Takes a string to compare with.</p>
<p>Returns: an integer representing the edit distance between the source and the passed argument.</p>
<p><b>Hashref</b> Argument: Takes a hashref containing:</p>
<ul> <li>list =&gt; \@array (array ref of strings to compare with)</li> <li><i>OPTIONAL</i> max_distance =&gt; $int (only return results with $int distance or less).</li> <li><i>OPTIONAL</i> backend =&gt; 'Some::Module::its_function' Any module that will take 2 arguments and returns an int. If the module fails to load, the function doesn't exist, or the function doesn't return a number when passed 2 strings, then &quot;backend&quot; remains unchanged.  <pre>        # Override defaults and use Text::Levenshtein::Damerau::PP's pp_edistance()
        $tld-&gt;dld({ list=&gt; \@list, backend =&gt; 'Text::Levenshtein::Damerau::PP::pp_edistance');
        # Override defaults and use Text::Levenshtein::Damerau::XS's xs_edistance()
        use Text::Levenshtein::Damerau;
        requires Text::Levenshtein::Damerau::XS;
        ...
        $tld-&gt;dld({ list=&gt; \@list, backend =&gt; 'Text::Levenshtein::Damerau::XS::xs_edistance');
    </pre> </li>
</ul>
<p>Returns: hashref with each word from the passed list as keys, and their edit distance (if less than max_distance, which is unlimited by default).</p>

<pre>        my $tld = Text::Levenshtein::Damerau-&gt;new('Neil');
        print $tld-&gt;dld( 'Niel' );
        # prints 1
        #or if you want to check the distance of various items in a list
        my @names_list = ('Niel','Jack');
        my $tld = Text::Levenshtein::Damerau-&gt;new('Neil');
        my $d_ref = $tld-&gt;dld({ list=&gt; \@names_list }); # pass a list, returns a hash ref
        print $d_ref-&gt;{'Niel'}; #prints 1
        print $d_ref-&gt;{'Jack'}; #prints 4
</pre> <h3>$tld-&gt;dld_best_match</h3>
<p>Argument: an array reference of strings.</p>
<p>Returns: the string with the smallest edit distance between the source and the array of strings passed.</p>
<p>Takes distance of $tld source against every item in @targets, then returns the string of the best match.</p>

<pre>        my $tld = Text::Levenshtein::Damerau-&gt;new('Neil');
        my @name_spellings = ('Niel','Neell','KNiel');
        print $tld-&gt;dld_best_match({ list=&gt; \@name_spellings });
        # prints Niel
</pre> <h3>$tld-&gt;dld_best_distance</h3>
<p>Arguments: an array reference of strings.</p>
<p>Returns: the smallest edit distance between the source and the array reference of strings passed.</p>
<p>Takes distance of $tld source against every item in the passed array, then returns the smallest edit distance.</p>

<pre>        my $tld = Text::Levenshtein::Damerau-&gt;new('Neil');
        my @name_spellings = ('Niel','Neell','KNiel');
        print $tld-&gt;dld_best_distance({ list =&gt; \@name_spellings });
        # prints 1
</pre> <h2>EXPORTABLE METHODS</h2> <h3>edistance</h3>
<p>Arguments: source string and target string.</p>
<dl> 
<dt>•</dt> 
<dd><i>OPTIONAL 3rd argument</i> int (max distance; only return results with $int distance or less). 0 = unlimited. Default = 0.</dd>
</dl>
<p>Returns: int that represents the edit distance between the two argument. -1 if max distance is set and reached.</p>
<p>Wrapper function to take the edit distance between a source and target string. It will attempt to use, in order:</p>
<ul> <li>Text::Levenshtein::Damerau::XS <b>xs_edistance</b></li> <li>Text::Levenshtein::Damerau::PP <b>pp_edistance</b></li>
</ul>

<pre>        use Text::Levenshtein::Damerau qw/edistance/;
        print edistance('Neil','Niel');
        # prints 1
</pre> <h2>SEE ALSO</h2>
<ul> <li>&lt;https://github.com/ugexe/Text--Levenshtein--Damerau&gt; <i>Repository</i></li> <li>&lt;http://en.wikipedia.org/wiki/Damerau%E2%80%93Levenshtein_distance&gt; <i>Damerau levenshtein explanation</i></li> <li>Text::Fuzzy <i>Regular levenshtein distance</i></li>
</ul> <h2>BUGS</h2>
<p>Please report bugs to:</p>
<p>&lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Text-Levenshtein-Damerau&gt;</p> <h2>AUTHOR</h2>
<p>Nick Logan &lt;<i>ug@skunkds.com</i>&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
