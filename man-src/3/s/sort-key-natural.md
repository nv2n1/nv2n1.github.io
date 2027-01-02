---
title: "Sort::Key::Natural(3)"
name: "sort-key-natural"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sort-key-natural/"
description: "Sort::Key::Natural – fast natural sorting"
---

<p>Sort::Key::Natural – fast natural sorting</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sort::Key::Natural qw(natsort);
    my @data = qw(foo1 foo23 foo6 bar12 bar1
                  foo bar2 bar-45 foomatic b-a-r-45);
    my @sorted = natsort @data;
    print "@sorted\n";
    # prints:
    #   b-a-r-45 bar1 bar2 bar12 bar-45 foo foo1 foo6 foo23 foomatic
    use Sort::Key::Natural qw(natkeysort);
    my @objects = (...);
    my @sorted = natkeysort { $_-&gt;get_id } @objects;</code></pre><h2>DESCRIPTION</h2>
<p>This module extends the Sort::Key family of modules to support natural sorting.</p>
<p>Under natural sorting, strings are split at word and number boundaries, and the resulting substrings are compared as follows:</p>
<ul> <li>numeric substrings are compared numerically</li> <li>alphabetic substrings are compared lexically</li> <li>numeric substrings come always before alphabetic substrings</li>
</ul>
<p>Spaces, symbols and non-printable characters are only considered for splitting the string into its parts but not for sorting. For instance &quot;foo-bar-42&quot; is broken in three substrings &quot;foo&quot;, &quot;bar&quot; and 42 and after that the dashes are ignored.</p>
<p>Note, that the sorting is case sensitive. To do a case insensitive sort you have to convert the keys explicitly:</p>

<pre>  my @sorted = natkeysort { lc $_ } @data
</pre>
<p>Also, once this module is loaded, the new type &quot;natural&quot; (or &quot;nat&quot;) will be available from Sort::Key::Maker. For instance:</p>

<pre>  use Sort::Key::Natural;
  use Sort::Key::Maker i_rnat_keysort =&gt; qw(integer -natural);
</pre>
<p>creates a multi-key sorter &quot;i_rnat_keysort&quot; accepting two keys, the first to be compared as an integer and the second in natural descending order.</p>
<p>There is also an alternative set of natural sorting functions that recognize floating point numbers. They use the key type &quot;natwf&quot; (abbreviation of &quot;natural_with_floats&quot;).</p> <h3>FUNCTIONS</h3>
<p>the functions that can be imported from this module are:</p>
<dl> 
<dt>natsort @data</dt> 
<dd>returns the elements of @data sorted in natural order.</dd> 
<dt>rnatsort @data</dt> 
<dd>returns the elements of @data sorted in natural descending order.</dd> 
<dt>natkeysort { CALC_KEY($_) } @data</dt> 
<dd>returns the elements on @array naturally sorted by the keys resulting from applying them &quot;CALC_KEY&quot;.</dd> 
<dt>rnatkeysort { CALC_KEY($_) } @data</dt> 
<dd>is similar to &quot;natkeysort&quot; but sorts the elements in descending order.</dd> 
<dt>natsort_inplace @data</dt> 
 
<dt>rnatsort_inplace @data</dt> 
 
<dt>natkeysort_inplace { CALC_KEY($_) } @data</dt> 
 
<dt>rnatkeysort_inplace { CALC_KEY($_) } @data</dt> 
<dd>these functions are similar respectively to &quot;natsort&quot;, &quot;rnatsort&quot;, &quot;natsortkey&quot; and &quot;rnatsortkey&quot;, but they sort the array @data in place.</dd> 
<dt>$key = mkkey_natural $string</dt> 
<dd>given $string, returns a key that can be compared lexicographically to another key obtained in the same manner, results in the same order as comparing the former strings as in the natural order. <p>If the argument $key is not provided it defaults to $_.</p> </dd> 
<dt>natwfsort @data</dt> 
 
<dt>rnatwfsort @data</dt> 
 
<dt>natwfkeysort { CALC_KEY($_) } @data</dt> 
 
<dt>rnatwfkeysort { CALC_KEY($_) } @data</dt> 
 
<dt>natwfsort_inplace @data</dt> 
 
<dt>rnatwfsort_inplace @data</dt> 
 
<dt>natwfkeysort_inplace { CALC_KEY($_) } @data</dt> 
 
<dt>rnatwfkeysort_inplace { CALC_KEY($_) } @data</dt> 
 
<dt>mkkey_natural_with_floats $key</dt> 
<dd>this ugly named set of functions perform in the same way as its s/natwf/nat/ counterpart with the difference that they honor floating point numbers embedded inside the strings. <p>In this context a floating point number is a string matching the regular expression &quot;/[+\-]?\d+(\.\d*)?/&quot;. Note that numbers with an exponent part (i.e. 1.12E-12) are not recognized as such.</p> <p>Note also that numbers without an integer part (i.e. .2 or -.12) are not supported either.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Sort::Key, Sort::Key::Maker.</p>
<p>Other module providing similar functionality is Sort::Naturally.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2006, 2012, 2014 by Salvador Fandiño, &lt;sfandino@yahoo.com&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.4 or, at your option, any later version of Perl 5 you may have available.</p>
