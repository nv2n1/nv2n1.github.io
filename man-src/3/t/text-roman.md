---
title: "Text::Roman(3)"
name: "text-roman"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-roman/"
description: "Text::Roman – Allows conversion between Roman and Arabic algarisms."
---

<p>Text::Roman – Allows conversion between Roman and Arabic algarisms.</p> <h2>VERSION</h2>
<p>version 3.5</p> <h2>SYNOPSIS</h2>
<pre><code>    #!/usr/bin/env perl
    use strict;
    use warnings;
    use Text::Roman qw(:all);
    print int2roman(123), "\n";
    my $roman = "XXXV";
    print roman2int($roman), "\n" if isroman($roman);
    my $milhar = 'L_X_XXIII'; # = 60,023
    print milhar2int($milhar), "\n" if ismilhar($milhar);</code></pre><h2>DESCRIPTION</h2>
<p>This package supports both conventional Roman algarisms (which range from <i>1</i> to <i>3999</i>) and Milhar Romans, a variation which uses a bar across the algarism to indicate multiplication by <i>1_000</i>. For the purposes of this module, acceptable syntax consists of an underscore suffixed to the algarism e.g. IV_V = <i>4_005</i>. The term Milhar apparently derives from the Portuguese word for &quot;thousands&quot; and the range of this notation extends the range of Roman numbers to <i>3999 * 1000 + 3999 = 4_002_999</i>.</p>
<p>Note: the functions in this package treat Roman algarisms in a case-insensitive manner such that &quot;VI&quot; == &quot;vI&quot; == &quot;Vi&quot; == &quot;vi&quot;.</p>
<p>The following functions may be imported into the caller package by name:</p> <h2>FUNCTIONS</h2> <h3>isroman</h3>
<p>Tests a string to be a valid Roman algarism. Returns a boolean value.</p> <h3>int2roman</h3>
<p>Converts an integer expressed in Arabic numerals, to its corresponding Roman algarism. If the integer provided is out of the range expressible in Roman notation, an <i>undef</i> is returned.</p> <h3>roman2int</h3>
<p>Does the converse of &quot;int2roman&quot;, converting a Roman algarism to its integer value.</p> <h3>ismilhar</h3>
<p>Determines whether a string qualifies as a Milhar Roman algarism.</p> <h3>milhar2int</h3>
<p>Converts a Milhar Roman algarism to an integer.</p> <h3>ismroman/mroman2int/roman</h3>
<p>These functions belong to the module's old interface and are considered deprecated. Do not use them in new code and they will eventually be discontinued; they map as follows:</p>
<ul> <li>ismroman =&gt; <b>ismilhar</b></li> <li>mroman2int =&gt; <b>milhar2int</b></li> <li>roman =&gt; <b>int2roman</b></li>
</ul> <h2>CHANGES</h2>
<p>Some changes worth noting from this module's previous incarnation:</p>
<dl> 
<dt><i>namespace imports</i></dt> 
<dd>The call to <b>use</b> must now explicitly request function names imported into it's namespace.</dd> 
<dt><i>argument defaults/void context</i></dt> 
<dd>All functions now will operate on <b></b><b>$_</b><b></b> when no arguments are passed, and will set <b></b><b>$_</b><b></b> when called in a void context. This allows for writing code like:  <pre>    @x = qw/V III XI IV/;
    roman2int() for @x;
    print join(&quot;-&quot;, @x);
    </pre> <p>instead of the uglier:</p>  <pre>    @x = qw/V III XI IV/;
    $_ = roman2int($_) for @x;
    print join(&quot;-&quot;, @x);
    </pre> </dd>
</dl> <h2>SPECIFICATION</h2>
<p>Roman algarisms may be described using the following BNF-like formula:</p>

<pre>    a   = I{1,3}
    b   = V\a?|IV|\a
    e   = X{1,3}\b?|X{0,3}IX|\b
    ee  = IX|\b
    f   = L\e?|XL\ee?|\e
    g   = C{1,3}\f?|C{0,3}XC\ee?|\f
    gg  = XC\ee?|\f
    h   = D\g?|CD\gg?|\g
    j   = M{1,3}\h?|M{0,3}CM\gg?|\h
</pre> <h2>REFERENCES</h2>
<p>For a description of the Roman numeral system see: &lt;http://www.novaroma.org/via_romana/numbers.html&gt;. A reference to Milhar Roman alagarisms (in Portuguese) may be found at: &lt;http://web.archive.org/web/20020819094718/http://www.estado.com.br/redac/norn-nro.html&gt;.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This module was originally written by Peter de Padua Krauss and submitted to CPAN by Stanislaw Pusep &lt;https://metacpan.org/author/SYP&gt; who has relinquished control to Erick Calder &lt;https://metacpan.org/author/ECALDER&gt; since the original author has never maintained it and can no longer be reached.</p>
<p>Erick have completely rewritten the module, implementing simpler algorithms to perform the same functionality, adding a test suite, a Changes file, etc. and providing more comprehensive documentation.</p>
<p>Ten years later, Stanislaw returned as a maintainer.</p> <h2>AUTHOR</h2>
<p>Stanislaw Pusep &lt;stas@sysd.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003 by Erick Calder &lt;ecalder@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
