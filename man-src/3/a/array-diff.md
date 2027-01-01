---
title: "Array::Diff(3)"
name: "array-diff"
section: "3"
letter: "a"
url: "/docs/linux/man/3-array-diff/"
description: "Array::Diff – Find the differences between two arrays"
---

<p>Array::Diff – Find the differences between two arrays</p> <h2>SYNOPSIS</h2>
<pre><code>    my @old = ( 'a', 'b', 'c' );
    my @new = ( 'b', 'c', 'd' );
    my $diff = Array::Diff-&gt;diff( \@old, \@new );
    $diff-&gt;count   # 2
    $diff-&gt;added   # [ 'd' ];
    $diff-&gt;deleted # [ 'a' ];</code></pre><h2>DESCRIPTION</h2>
<p>This module compares two <b>pre-sorted</b> arrays and returns the added or deleted elements in two separate arrays. It's a simple wrapper around Algorithm::Diff.</p>
<p><b>Note</b>: the arrays must be sorted before you call &quot;diff&quot;.</p>
<p>And if you need more complex array tools, check Array::Compare.</p> <h2>METHODS</h2>
<dl> 
<dt>new ()</dt> 
<dd>Create a new &quot;Array::Diff&quot; object.</dd> 
<dt>diff ( OLD, NEW )</dt> 
<dd>Compute the differences between two arrays. The results are stored in the &quot;added&quot;, &quot;deleted&quot;, and &quot;count&quot; properties that may be examined using the corresponding methods. <p>This method may be invoked as an object method, in which case it will recalculate the differences and repopulate the &quot;count&quot;, &quot;added&quot;, and &quot;removed&quot; properties, or as a static method, in which case it will return a newly-created &quot;Array::Diff&quot; object with the properties set appropriately.</p> </dd> 
<dt>added ( [VALUES ] )</dt> 
<dd>Get or set the elements present in the &quot;NEW&quot; array and absent in the &quot;OLD&quot; one at the comparison performed by the last &quot;diff()&quot; invocation.</dd> 
<dt>deleted ( [VALUES] )</dt> 
<dd>Get or set the elements present in the &quot;OLD&quot; array and absent in the &quot;NEW&quot; one at the comparison performed by the last &quot;diff()&quot; invocation.</dd> 
<dt>count ( [VALUE] )</dt> 
<dd>Get or set the total number of added or deleted elements at the comparison performed by the last &quot;diff()&quot; invocation. This count should be equal to the sum of the number of elements in the &quot;added&quot; and &quot;deleted&quot; properties.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Array::Compare - performs the same function as this module, but has options for controlling how it works.</p>
<p>List::Compare - similar functionality, but again with more options.</p>
<p>Algorithm::Diff - the underlying implementation of the diff algorithm. If you've got Algorithm::Diff::XS installed, that will be used.</p>
<p>YAML::Diff - find difference between two YAML documents.</p>
<p>HTML::Differences - find difference between two HTML documents. This uses a more sane approach than HTML::Diff.</p>
<p>XML::Diff - find difference between two XML documents.</p>
<p>Hash::Diff - find the differences between two Perl hashes.</p>
<p>Data::Diff - find difference between two arbitrary data structures.</p>
<p>Text::Diff - can find difference between two inputs, which can be data structures or file names.</p> <h2>AUTHOR</h2>
<p>Daisuke Murase &lt;typester@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2009 by Daisuke Murase.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
