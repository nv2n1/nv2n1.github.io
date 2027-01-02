---
title: "Validation::Class::Mapping(3)"
name: "validation-class-mapping"
section: "3"
letter: "v"
url: "/docs/linux/man/3-validation-class-mapping/"
description: "Validation::Class::Mapping – Generic Container Class for a Hash Reference"
---

<p>Validation::Class::Mapping – Generic Container Class for a Hash Reference</p> <h2>VERSION</h2>
<p>version 7.900059</p> <h2>SYNOPSIS</h2>
<pre><code>    use Validation::Class::Mapping;
    my $foos = Validation::Class::Mapping-&gt;new;
    $foos-&gt;add(foo =&gt; 'one foo');
    $foos-&gt;add(bar =&gt; 'one bar');
    print $foos-&gt;count; # 2 objects</code></pre><h2>DESCRIPTION</h2>
<p>Validation::Class::Mapping is a container class that provides general-purpose functionality for hashref objects.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    my $self = Validation::Class::Mapping-&gt;new;
</pre> <h3>add</h3>
<pre>    $self = $self-&gt;add(foo =&gt; 1, bar =&gt; 2);
</pre> <h3>clear</h3>
<pre>    $self = $self-&gt;clear;
</pre> <h3>count</h3>
<pre>    my $count = $self-&gt;count;
</pre> <h3>delete</h3>
<pre>    $value = $self-&gt;delete($name);
</pre> <h3>defined</h3>
<pre>    $true if $self-&gt;defined($name) # defined
</pre> <h3>each</h3>
<pre>    $self = $self-&gt;each(sub{
        my ($key, $value) = @_;
    });
</pre> <h3>exists</h3>
<pre>    $true if $self-&gt;exists($name) # exists
</pre> <h3>get</h3>
<pre>    my $value = $self-&gt;get($name); # i.e. $self-&gt;{$name}
</pre> <h3>grep</h3>
<pre>    $new_list = $self-&gt;grep(qr/update_/);
</pre> <h3>has</h3>
<pre>    $true if $self-&gt;has($name) # defined or exists
</pre> <h3>hash</h3>
<pre>    my $hash = $self-&gt;hash;
</pre> <h3>iterator</h3>
<pre>    my $next = $self-&gt;iterator();
    # defaults to iterating by keys but accepts: sort, rsort, nsort, or rnsort
    # e.g. $self-&gt;iterator('sort', sub{ (shift) cmp (shift) });
    while (my $item = $next-&gt;()) {
        # do something with $item (value)
    }
</pre> <h3>keys</h3>
<pre>    my @keys = $self-&gt;keys;
</pre> <h3>list</h3>
<pre>    my %hash = $self-&gt;list;
</pre> <h3>merge</h3>
<pre>    $self-&gt;merge($hashref);
</pre> <h3>nsort</h3>
<pre>    my @keys = $self-&gt;nsort;
</pre> <h3>pairs</h3>
<pre>    my @pairs = $self-&gt;pairs;
    # or filter using $self-&gt;pairs('grep', $regexp);
    foreach my $pair (@pairs) {
        # $pair-&gt;{key} is $pair-&gt;{value};
    }
</pre> <h3>rmerge</h3>
<pre>    $self-&gt;rmerge($hashref);
</pre> <h3>rnsort</h3>
<pre>    my @keys = $self-&gt;rnsort;
</pre> <h3>rsort</h3>
<pre>    my @keys = $self-&gt;rsort;
</pre> <h3>sort</h3>
<pre>    my @keys = $self-&gt;sort(sub{...});
</pre> <h3>values</h3>
<pre>    my @values = $self-&gt;values;
</pre> <h2>AUTHOR</h2>
<p>Al Newkirk &lt;anewkirk@ana.io&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Al Newkirk.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
