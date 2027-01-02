---
title: "Chemistry::Formula(3)"
name: "chemistry-formula"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chemistry-formula/"
description: "Chemistry::Formula – Enumerate elements in a chemical formula"
---

<p>Chemistry::Formula – Enumerate elements in a chemical formula</p> <h2>SYNOPSIS</h2>
<pre><code>   use Chemistry::Formula qw(parse_formula);
   parse_formula('Pb (H (TiO3)2 )2 U [(H2O)3]2', \%count);</code></pre><p>That is obviously not a real compound, but it demonstrates the capabilities of the routine. This returns</p><pre><code>  %count = (
            'O' =&gt; 18,
            'H' =&gt; 14,
            'Ti' =&gt; 4,
            'U' =&gt; 1,
            'Pb' =&gt; 1
           );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a function which parses a string containing a chemical formula and returns the number of each element in the string. It can handle nested parentheses and square brackets and correctly computes stoichiometry given numbers outside the (possibly nested) parentheses.</p>
<p>No effort is made to evaluate the chemical plausibility of the formula. The example above parses just fine using this module, even though it is clearly not a viable compound. Charge balancing, bond valence, and so on is beyond the scope of this module.</p>
<p>Only one function is exported, &quot;parse_formula&quot;. This takes a string and a hash reference as its arguments and returns 0 or 1.</p>

<pre>    $ok = parse_formula('PbTiO3', \%count);
</pre>
<p>If the formula was parsed without trouble, &quot;parse_formula&quot; returns 1. If there was any problem, it returns 0 and $count{error} is filled with a string describing the problem. It throws an error afer the <b>first</b> error encountered without testing the rest of the string.</p>
<p>If the formula was parsed correctly, the %count hash contains element symbols as its keys and the number of each element as its values.</p>
<p>Here is an example of a program that reads a string from the command line and, for the formula unit described in the string, writes the weight and absorption in barns.</p>

<pre>    use Data::Dumper;
    use Xray::Absorption;
    use Chemistry::Formula qw(parse_formula);
    parse_formula($ARGV[0], \%count);
    print  Data::Dumper-&gt;Dump([\%count], [qw(*count)]);
    my ($weight, $barns) = (0,0);
    foreach my $k (keys(%$count)) {
      $weight +=
        Xray::Absorption -&gt; get_atomic_weight($k) * $count{$k};
      $barns  +=
        Xray::Absorption -&gt; cross_section($k, 9000) * $count{$k};
    };
    printf &quot;This weighs %.3f amu and absorbs %.3f barns at 9 keV.\n&quot;,
      $weight, $barns;
</pre>
<p>Pretty simple.</p>
<p>The parser is not brilliant. Here are the ground rules:</p>
<dl> 
<dt>1.</dt> 
<dd>Element symbols must be first letter capitalized.</dd> 
<dt>2.</dt> 
<dd>Whitespace is unimportant -- it will be removed from the string. So will dollar signs, underscores, and curly braces (in an attempt to handle TeX). Also a sequence like this: '/sub 3/' will be converted to '3' (in an attempt to handle INSPEC).</dd> 
<dt>3.</dt> 
<dd>Numbers can be integers or floating point numbers. Things like 5, 0.5, 12.87, and .5 are all acceptible, as is exponential notation like 1e-2. Note that exponential notation must use a leading number to avoid confusion with element symbols. That is, 1e-2 is ok, but e-2 is not.</dd> 
<dt>4.</dt> 
<dd>Uncapitalized symbols or unrecognized symbols will flag an error.</dd> 
<dt>5.</dt> 
<dd>An error will be flagged if the number of open parens is different from the number of close parens.</dd> 
<dt>6.</dt> 
<dd>An error will be flagged if any unusual symbols are found in the string.</dd>
</dl> <h2>ACKNOWLEDGMENTS</h2>
<p>This was written at the suggestion of Matt Newville, who tested early versions.</p>
<p>The routine &quot;matchingbrace&quot; was swiped from the C::Scan module, which can be found on CPAN. C::Scan is maintained by Hugo van der Sanden.</p> <h2>AUTHOR</h2>
<p>Bruce Ravel &lt;bravel AT bnl DOT gov&gt;</p>
<p>http://cars9.uchicago.edu/~ravel/software/</p>
<p>SVN repository: http://cars9.uchicago.edu/svn/libperlxray/</p>
