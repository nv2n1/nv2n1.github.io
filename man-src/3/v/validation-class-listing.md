---
title: "Validation::Class::Listing(3)"
name: "validation-class-listing"
section: "3"
letter: "v"
url: "/docs/linux/man/3-validation-class-listing/"
description: "Validation::Class::Listing – Generic Container Class for an Array Reference"
---

<p>Validation::Class::Listing – Generic Container Class for an Array Reference</p> <h2>VERSION</h2>
<p>version 7.900059</p> <h2>SYNOPSIS</h2>
<pre><code>    use Validation::Class::Listing;
    my $foos = Validation::Class::Listing-&gt;new;
    $foos-&gt;add('foo');
    $foos-&gt;add('bar', 'baz');
    print $foos-&gt;count; # 3 objects</code></pre><h2>DESCRIPTION</h2>
<p>Validation::Class::Listing is a container class that provides general-purpose functionality for arrayref objects.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    my $self = Validation::Class::Listing-&gt;new;
</pre> <h3>add</h3>
<pre>    $self = $self-&gt;add('foo', 'bar');
</pre> <h3>clear</h3>
<pre>    $self = $self-&gt;clear;
</pre> <h3>count</h3>
<pre>    my $count = $self-&gt;count;
</pre> <h3>delete</h3>
<pre>    $value = $self-&gt;delete($index);
</pre> <h3>defined</h3>
<pre>    $true if $self-&gt;defined($name) # defined
</pre> <h3>each</h3>
<pre>    $self = $self-&gt;each(sub{
        my ($index, $value) = @_;
    });
</pre> <h3>first</h3>
<pre>    my $value = $self-&gt;first;
</pre> <h3>get</h3>
<pre>    my $value = $self-&gt;get($index); # i.e. $self-&gt;[$index]
</pre> <h3>grep</h3>
<pre>    $new_list = $self-&gt;grep(qr/update_/);
</pre> <h3>has</h3>
<pre>    $true if $self-&gt;has($name) # defined
</pre> <h3>iterator</h3>
<pre>    my $next = $self-&gt;iterator();
    # defaults to iterating by keys but accepts sort, rsort, nsort, or rnsort
    # e.g. $self-&gt;iterator('sort', sub{ (shift) cmp (shift) });
    while (my $item = $next-&gt;()) {
        # do something with $item
    }
</pre> <h3>join</h3>
<pre>    my $string = $self-&gt;join($delimiter);
</pre> <h3>last</h3>
<pre>    my $value = $self-&gt;last;
</pre> <h3>list</h3>
<pre>    my @list = $self-&gt;list;
</pre> <h3>nsort</h3>
<pre>    my @list = $self-&gt;nsort;
</pre> <h3>pairs</h3>
<pre>    my @pairs = $self-&gt;pairs;
    # or filter using $self-&gt;pairs('grep', $regexp);
    foreach my $pair (@pairs) {
        # $pair-&gt;{index} is $pair-&gt;{value};
    }
</pre> <h3>rnsort</h3>
<pre>    my @list = $self-&gt;rnsort;
</pre> <h3>rsort</h3>
<pre>    my @list = $self-&gt;rsort;
</pre> <h3>sort</h3>
<pre>    my @list = $self-&gt;sort(sub{...});
</pre> <h3>unique</h3>
<pre>    my @list = $self-&gt;unique();
</pre> <h2>AUTHOR</h2>
<p>Al Newkirk &lt;anewkirk@ana.io&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Al Newkirk.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
