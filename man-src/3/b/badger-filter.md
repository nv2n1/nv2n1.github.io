---
title: "Badger::Filter(3)"
name: "badger-filter"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-filter/"
description: "Badger::Filter – object for simple filtering"
---

<p>Badger::Filter – object for simple filtering</p> <h2>SYNOPSIS</h2>
<pre><code>    use Badger::Filter;
    
    # filter to only include certain things
    my $filter = Badger::Filter-&gt;new(
        include =&gt; [
            'meat',
            qr/beer|wine/,
            sub { $_[0] eq 'soda' },
        ],
    );
    # filter to only exclude certain things
    my $filter = Badger::Filter-&gt;new(
        exclude =&gt; [
            'cheese',
            qr/alcohol-free|salad|diet/,
            sub { $_[0] eq 'diet soda' },
        ],
    );
    # filter to include and exclude
    my $filter = Badger::Filter-&gt;new(
        include =&gt; [
            ...
        ],
        exclude =&gt; [
            ...
        ],
    );
    # filtering items
    my @items = $filter-&gt;accept(
        'meat', 'cheese', 'potato salad', 'green salad',
        'beer', 'alcohol-free beer',
        'wine', 'soda', 'diet soda'
    );</code></pre><h2>DESCRIPTION</h2>
<p>This module defines a simple object for filtering data. Items can be included and/or excluded via a simple set of rules.</p>

<pre>    use Badger::Filter;
    
    my $filter = Badger::Filter-&gt;new(
        include =&gt; [
            # inclusion rules
        ],
        exclude =&gt; [
            # exclusion rules
        ],
    );
</pre>
<p>The rules that can be specified in either include or exclude options can be simple strings, regular expressions, hash or list references.</p>

<pre>    my $filter = Badger::Filter-&gt;new(
        include =&gt; [
            'meat',                     # fixed string
            qr/beer|wine/,              # regular expression
            sub { $_[0] eq 'soda' },    # subroutine,
            {
                foo =&gt; 1,               # 'foo' fixed string
                bar =&gt; 1,               # 'bar' fixed string
                baz =&gt; 0,               # ignored (not a true value)
            },
        ],
    );
</pre>
<p>The <b>accept()</b> method returns any items that match any of the include rules and don't match any exclude rules.</p>

<pre>    my @matching = $filter-&gt;accept(@candidates);
</pre>
<p>If there are any include rules, then a candidate item must match at least one of them to be included. If there aren't any include rules then the candidate is assumed to be included by default.</p>
<p>All candidates that are included are then filtered through the exclude rules. If a candidate matches an exclude rule then it is rejected. If it doesn't match an exclude rule, or there aren't any exclude rules defined then the candidate item is accepted.</p> <h2>CONFIGURATION OPTIONS</h2> <h3>include</h3>
<p>One or more items that should be included (i.e. not filtered out) by the filter. This can be any of:</p>
<ul> <li>A simple string. This should match a candidate string exactly for it to be included.</li> <li>A string containing a '*' wildcard character, e.g. &quot;foo/*&quot;. The star is used to represent any sequence of characters.</li> <li>A regular expression. This should match a candidate string for it to be included.</li> <li>A code reference. The function will be called, passing the candidate as the only argument. It should return any TRUE value if the item should be included or false if not.</li> <li>A hash reference. All keys in the hash reference with corresponding values set to any TRUE value are considered to be simple, static strings that a candidate string should match.</li> <li>A list reference. Containing any of the above.</li>
</ul> <h3>exclude</h3>
<p>One or more items that should be excluded (i.e. filtered out) by the filter. This can be any of the same argument types as for include.</p> <h2>METHODS</h2> <h3>new(%options)</h3>
<p>Constructor method.</p>

<pre>    my $filter = Badger::Filter-&gt;new(
        include =&gt; ['badger'],
        exclude =&gt; ['ferret'],
    );
</pre> <h3>accept(@items)</h3>
<p>Returns a list (in list context) or reference to a list (in scalar context) of all items passed as arguments that are accepted (passed through) by the filter. Each item is tested via a call to <b>item_accepted()</b>.</p> <h3>reject(@items)</h3>
<p>Returns a list (in list context) or reference to a list (in scalar context) of all items passed as arguments that are rejected by the filter. Each item is tested via a call to <b>item_rejected()</b>).</p> <h3>item_accepted($item)</h3>
<p>Return true if the item is included (via a call to the <b>item_included()</b> method) and not excluded (ditto to item_excluded).</p>

<pre>    my $accept = $filter-&gt;item_accepted($candidate);
</pre> <h3>item_rejected($item)</h3>
<p>Return the logical opposite of <b>accepted()</b>.</p>

<pre>    my $reject = $filter-&gt;item_rejected($candidate);
</pre> <h3>item_included($item)</h3>
<p>Tests if $item should be included by the filter (i.e. passed through, NOT filtered out).</p>
<p>If there is no include specification defined then the item is accepted by default (return value is TRUE).</p>
<p>If there is an include specification then the item must match any one of the include checks for it to be included (returns TRUE), otherwise it is rejected (returns FALSE).</p> <h3>item_excluded($item)</h3>
<p>Tests if $item should be excluded by the filter (i.e. NOT passed through, filtered out).</p>
<p>If there is no exclude specification defined then the item is accepted by default. In this case, the return value is FALSE (i.e. item is NOT excluded, thus it is included).</p>
<p>If there is an exclude specification then the item will be excluded (return value is TRUE) if it matches any of the exclude checks. Otherwise the method returns FALSE to indicate that the item is NOT excluded (i.e. included).</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
