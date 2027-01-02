---
title: "CSAF::Util::List(3)"
name: "csaf-util-list"
section: "3"
letter: "c"
url: "/docs/linux/man/3-csaf-util-list/"
description: "CSAF::Util::List – (Mojo like) collection utility"
---

<p>CSAF::Util::List – (Mojo like) collection utility</p> <h2>SYNOPSIS</h2>
<pre><code>    use CSAF::Util::List;
    my $collection = CSAF::Util::List-&gt;new( qw[foo bar baz] );</code></pre><h2>DESCRIPTION</h2>
<p>CSAF::Util::List is a collection utility.</p> <h3>METHODS</h3>
<dl> 
<dt>TO_JSON</dt> 
<dd>Alias for &quot;to_array&quot;.</dd> 
<dt>add</dt> 
<dd>Alias for &quot;item&quot;.</dd> 
<dt>each</dt> 
<dd>Evaluate callback for each element in collection.  <pre>    foreach my $item ($c-&gt;each) {
        [...]
    }
    my $collection = $c-&gt;each(sub {...});
    $c-&gt;each(sub {
        my ($value, $idx) = @_;
        [...]
    });
    </pre> </dd> 
<dt>first</dt> 
<dd>Get the first element of collection.</dd> 
<dt>grep</dt> 
<dd>Filter items.  <pre>    my $filtered = $c-&gt;grep(sub { $_ eq 'foo' });
    </pre> </dd> 
<dt>item</dt> 
<dd>Add a new item in collection.  <pre>    $c-&gt;item('foo');
    $c-&gt;item(sub {...});
    </pre> </dd> 
<dt>items</dt> 
<dd>Get the list of collection items.</dd> 
<dt>join</dt> 
<dd>Join elements in collection.  <pre>    $c-&gt;join(', ');
    </pre> </dd> 
<dt>last</dt> 
<dd>Get the last element of collection.</dd> 
<dt>map</dt> 
<dd>Evaluate the callback and create a new collection.  <pre>    CSAF::Util::List-&gt;new(1,2,3)-&gt;map(sub { $_ * 2 });
    </pre> </dd> 
<dt>new</dt> 
<dd>Create a new collection.  <pre>    my $c = CSAF::Util::List-&gt;new( [foo bar baz] );
    </pre> </dd> 
<dt>size</dt> 
<dd>Number of item elements.</dd> 
<dt>to_array</dt> 
<dd>Return the collection array.</dd>
</dl> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/giterlizzi/perl-CSAF/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/giterlizzi/perl-CSAF&gt;</p>

<pre>    git clone https://github.com/giterlizzi/perl-CSAF.git
</pre> <h2>AUTHOR</h2>
<dl> 
<dt>•</dt> 
<dd>Giuseppe Di Terlizzi &lt;gdt@cpan.org&gt;</dd>
</dl> <h2>LICENSE AND COPYRIGHT</h2>
<p>This software is copyright (c) 2023-2025 by Giuseppe Di Terlizzi.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
