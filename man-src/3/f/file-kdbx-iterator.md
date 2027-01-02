---
title: "File::KDBX::Iterator(3)"
name: "file-kdbx-iterator"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-kdbx-iterator/"
description: "File::KDBX::Iterator – KDBX database iterator"
---

<p>File::KDBX::Iterator – KDBX database iterator</p> <h2>VERSION</h2>
<p>version 0.906</p> <h2>SYNOPSIS</h2>
<pre><code>    my $kdbx = File::KDBX-&gt;load('database.kdbx', 'masterpw');
    $kdbx-&gt;entries
        -&gt;where(sub { $_-&gt;title =~ /bank/i })
        -&gt;order_by('title')
        -&gt;limit(5)
        -&gt;each(sub {
            say $_-&gt;title;
        });</code></pre><h2>DESCRIPTION</h2>
<p>A buffered iterator compatible with and expanding upon Iterator::Simple, this provides an easy way to navigate a File::KDBX database. The documentation for <b>Iterator::Simple</b> documents functions and methods supported by this iterator that are not documented here, so consider that additional reading.</p> <h3>Buffer</h3>
<p>This iterator is buffered, meaning it can drain from an iterator subroutine under the hood, storing items temporarily to be accessed later. This allows features like &quot;peek&quot; and &quot;order_by&quot; which might be useful in the context of KDBX databases which are normally pretty small so draining an iterator completely isn't cost-prohibitive in terms of memory usage.</p>
<p>The way this works is that if you call an iterator without arguments, it acts like a normal iterator. If you call it with arguments, however, the arguments are added to the buffer. When called without arguments, the buffer is drained before the iterator function is. Using &quot;unget&quot; is equivalent to calling the iterator with arguments, and &quot;next&quot; is equivalent to calling the iterator without arguments.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    \&amp;iterator = File::KDBX::Iterator-&gt;new(\&amp;iterator);
</pre>
<p>Bless an iterator to augment it with buffering plus some useful utility methods.</p> <h3>next</h3>
<pre>    $item = $iterator-&gt;next;
    # OR equivalently
    $item = $iterator-&gt;();
    $item = $iterator-&gt;next(\&amp;query);
</pre>
<p>Get the next item or &quot;undef&quot; if there are no more items. If a query is passed, get the next matching item, discarding any unmatching items before the matching item. Example:</p>

<pre>    my $item = $iterator-&gt;next(sub { $_-&gt;label =~ /Gym/ });
</pre> <h3>peek</h3>
<pre>    $item = $iterator-&gt;peek;
</pre>
<p>Peek at the next item. Returns &quot;undef&quot; if the iterator is empty. This allows you to access the next item without draining it from the iterator. The same item will be returned the next time &quot;next&quot; is called.</p> <h3>unget</h3>
<pre>    # Replace buffer:
    $iterator-&gt;unget(\@items);
    # OR equivalently
    $iterator-&gt;(\@items);
    # Unshift onto buffer:
    $iterator-&gt;unget(@items);
    # OR equivalently
    $iterator-&gt;(@items);
</pre>
<p>Replace the buffer (first form) or unshift one or more items to the current buffer (second form).</p>
<p>See &quot;Buffer&quot;.</p> <h3>each</h3>
<pre>    @items = $iterator-&gt;each;
    $iterator-&gt;each(sub($item, $num, @args) { ... }, @args);
    $iterator-&gt;each($method_name, ...);
</pre>
<p>Get or act on the rest of the items. This method has three forms:</p>
<dl> 
<dt>1.</dt> 
<dd>Without arguments, &quot;each&quot; returns a list of the rest of the items.</dd> 
<dt>2.</dt> 
<dd>Pass a coderef to be called once per item, in order. Arguments to the coderef are the item itself (also available as $_), its index number and then any extra arguments that were passed to &quot;each&quot; after the coderef.</dd> 
<dt>3.</dt> 
<dd>Pass a string that is the name of a method to be called on each object, in order. Any extra arguments passed to &quot;each&quot; after the method name are passed through to each method call. This form requires each item be an object that &quot;can&quot; the given method.</dd>
</dl>
<p><b>NOTE:</b> This method drains the iterator completely, leaving it empty. See &quot;CAVEATS&quot;.</p> <h3>grep</h3> <h3>where</h3>
<pre>    \&amp;iterator = $iterator-&gt;grep(\&amp;query);
    \&amp;iterator = $iterator-&gt;grep(sub($item) { ... });
</pre>
<p>Get a new iterator draining from an existing iterator but providing only items that pass a test or are matched by a query. In its basic form this method is very much like perl's built-in grep function, except for iterators.</p>
<p>There are many examples of the various forms of this method at &quot;QUERY&quot; in File::KDBX.</p> <h3>map</h3>
<pre>    \&amp;iterator = $iterator-&gt;map(\&amp;code);
</pre>
<p>Get a new iterator draining from an existing iterator but providing modified items. In its basic form this method is very much like perl's built-in map function, except for iterators.</p> <h3>order_by</h3>
<pre>    \&amp;iterator = $iterator-&gt;sort_by($field, %options);
    \&amp;iterator = $iterator-&gt;sort_by(\&amp;get_value, %options);
</pre>
<p>Get a new iterator draining from an existing iterator but providing items sorted by an object field. Sorting is done using Unicode::Collate (if available) or &quot;cmp&quot; to sort alphanumerically. The &quot;\&amp;get_value&quot; subroutine is called once for each item and should return a string value. Options:</p>
<ul> <li>&quot;ascending&quot; - Order ascending if true, descending otherwise (default: true)</li> <li>&quot;case&quot; - If true, take case into account, otherwise ignore case (default: true)</li> <li>&quot;collate&quot; - If true, use <b>Unicode::Collate</b> (if available), otherwise use perl built-ins (default: true)</li> <li>Any <b>Unicode::Collate</b> option is also supported.</li>
</ul>
<p><b>NOTE:</b> This method drains the iterator completely and places the sorted items onto the buffer. See &quot;CAVEATS&quot;.</p> <h3>sort_by</h3>
<p>Alias for &quot;order_by&quot;.</p> <h3>norder_by</h3>
<pre>    \&amp;iterator = $iterator-&gt;nsort_by($field, %options);
    \&amp;iterator = $iterator-&gt;nsort_by(\&amp;get_value, %options);
</pre>
<p>Get a new iterator draining from an existing iterator but providing items sorted by an object field. Sorting is done numerically using &quot;&lt;=&gt;&quot;. The &quot;\&amp;get_value&quot; subroutine or $field accessor is called once for each item and should return a numerical value. Options:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;ascending&quot; - Order ascending if true, descending otherwise (default: true)</dd>
</dl>
<p><b>NOTE:</b> This method drains the iterator completely and places the sorted items onto the buffer. See &quot;CAVEATS&quot;.</p> <h3>nsort_by</h3>
<p>Alias for &quot;norder_by&quot;.</p> <h3>limit</h3>
<pre>    \&amp;iterator = $iterator-&gt;limit($count);
</pre>
<p>Get a new iterator draining from an existing iterator but providing only a limited number of items.</p>
<p>&quot;limit&quot; is an alias for &quot;$iterator-&gt;head($count)&quot; in Iterator::Simple.</p> <h3>to_array</h3>
<pre>    \@array = $iterator-&gt;to_array;
</pre>
<p>Get the rest of the items from an iterator as an arrayref.</p>
<p><b>NOTE:</b> This method drains the iterator completely, leaving it empty. See &quot;CAVEATS&quot;.</p> <h3>count</h3>
<pre>    $size = $iterator-&gt;count;
</pre>
<p>Count the rest of the items from an iterator.</p>
<p><b>NOTE:</b> This method drains the iterator completely but restores it to its pre-drained state. See &quot;CAVEATS&quot;.</p> <h3>size</h3>
<p>Alias for &quot;count&quot;.</p> <h2>CAVEATS</h2>
<p>Some methods attempt to drain the iterator completely before returning. For obvious reasons, this won't work for infinite iterators because your computer doesn't have infinite memory. This isn't a practical issue with <b>File::KDBX</b> lists which are always finite -- unless you do something weird like force a child group to be its own ancestor -- but I'm noting it here as a potential issue if you use this iterator class for other things (which you probably shouldn't do).</p>
<p>KDBX databases are always fully-loaded into memory anyway, so there's not a significant memory cost to draining an iterator completely.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/chazmcgarvey/File-KDBX/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Charles McGarvey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
