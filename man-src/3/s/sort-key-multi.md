---
title: "Sort::Key::Multi(3)"
name: "sort-key-multi"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sort-key-multi/"
description: "Sort::Key::Multi – simple multi-key sorts"
---

<p>Sort::Key::Multi – simple multi-key sorts</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sort::Key::Multi qw(sikeysort);
    my @data = qw(foo0 foo1 bar34 bar0 bar34 bar33 doz4)
    my @sisorted = sikeysort { /(\w+)(\d+)/} @data;</code></pre><h2>DESCRIPTION</h2>
<p>Sort::Key::Multi creates multi-key sorting subroutines and exports them to the caller package.</p>
<p>The names of the sorters are of the form &quot;xxxkeysort&quot; or &quot;xxxkeysort_inplace&quot;, where &quot;xxx&quot; determines the number and types of the keys as follows:</p>

<p>+ &quot;i&quot; indicates an integer key, &quot;u&quot; indicates an unsigned integer key, &quot;n&quot; indicates a numeric key, &quot;s&quot; indicates a string key and &quot;l&quot; indicates a string key that obeys locale order configuration.</p><p>+ Type characters can be prefixed by &quot;r&quot; to indicate reverse order.</p>
<p>+ A number following a type character indicates that the key type has to be repeated as many times (for instance &quot;i3&quot; is equivalent to &quot;iii&quot; and &quot;rs2&quot; is equivalent to &quot;rsrs&quot;).</p>
<p>+ Underscores (&quot;_&quot;) can be freely used between type indicators.</p> <p>For instance:</p>

<pre>   use Key::Sort::Multi qw(iirskeysort
                           i2rskeysort
                           i_i_rs__keysort
                           i2rs_keysort);
</pre>
<p>exports to the caller package fourth identical sorting functions that take two integer keys that are sorted in ascending order and one string key that is sorted in descending order.</p>
<p>The generated sorters take as first argument a subroutine that is used to extract the keys from the values which are passed inside $_, for example:</p>

<pre>  my @data = qw(1.3.foo 1.3.bar 2.3.bar 1.4.bar 1.7.foo);
  my @s = i2rs_keysort { split /\./, $_ } @data;
</pre> <h2>SEE ALSO</h2>
<p>For a more general multi-key sorter generator see Sort::Key::Maker.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2006, 2014 by Salvador Fandiño &lt;sfandino@yahoo.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.4 or, at your option, any later version of Perl 5 you may have available.</p>
