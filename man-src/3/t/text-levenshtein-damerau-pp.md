---
title: "Text::Levenshtein::Damerau::PP(3)"
name: "text-levenshtein-damerau-pp"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-levenshtein-damerau-pp/"
description: "Text::Levenshtein::Damerau::PP – Pure Perl Damerau Levenshtein edit distance."
---

<p>Text::Levenshtein::Damerau::PP – Pure Perl Damerau Levenshtein edit distance.</p> <h2>SYNOPSIS</h2>
<pre><code>        use Text::Levenshtein::Damerau::PP qw/pp_edistance/;
        print pp_edistance('Neil','Niel');
        # prints 1</code></pre><h2>DESCRIPTION</h2>
<p>Returns the true Damerau Levenshtein edit distance of strings with adjacent transpositions. Pure Perl implementation. Works correctly with utf8.</p>

<pre>        use Text::Levenshtein::Damerau::PP qw/pp_edistance/;
        use utf8;
        pp_edistance('ⓕⓞⓤⓡ','ⓕⓤⓞⓡ'), 
        # prints 1
</pre> <h2>METHODS</h2> <h3>pp_edistance</h3>
<p>Arguments: source string and target string.</p>
<dl> 
<dt>•</dt> 
<dd><i>OPTIONAL 3rd argument</i> int (max distance; only return results with $int distance or less). 0 = unlimited. Default = 0.</dd>
</dl>
<p>Returns: int that represents the edit distance between the two argument. Stops calculations and returns -1 if max distance is set and reached.</p>
<p>Function to take the edit distance between a source and target string. Contains the actual algorithm implementation.</p>

<pre>        use Text::Levenshtein::Damerau::PP qw/pp_edistance/;
        print pp_edistance('Neil','Niel');
        # prints 1
        print pp_edistance('Neil','Nielx',1);
        # prints -1
</pre> <h2>SEE ALSO</h2>
<ul> <li>Text::Levenshtein::Damerau</li> <li>Text::Levenshtein::Damerau::XS</li>
</ul> <h2>BUGS</h2>
<p>Please report bugs to:</p>
<p>&lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Text-Levenshtein-Damerau&gt;</p> <h2>AUTHOR</h2>
<p>Nick Logan &lt;<i>ug@skunkds.com</i>&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
