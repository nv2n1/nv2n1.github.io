---
title: "clone(3)"
name: "clone"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clone/"
description: "Clone – recursively copy Perl datatypes"
---

<p>Clone – recursively copy Perl datatypes</p> <h2>SYNOPSIS</h2>
<pre><code>    use Clone 'clone';
    my $data = {
       set =&gt; [ 1 .. 50 ],
       foo =&gt; {
           answer =&gt; 42,
           object =&gt; SomeObject-&gt;new,
       },
    };
    my $cloned_data = clone($data);
    $cloned_data-&gt;{foo}{answer} = 1;
    print $cloned_data-&gt;{foo}{answer};  # '1'
    print $data-&gt;{foo}{answer};         # '42'</code></pre><p>You can also add it to your class:</p><pre><code>    package Foo;
    use parent 'Clone';
    sub new { bless {}, shift }
    package main;
    my $obj = Foo-&gt;new;
    my $copy = $obj-&gt;clone;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a clone() method which makes recursive copies of nested hash, array, scalar and reference types, including tied variables and objects.</p>
<p>clone() takes a scalar argument and duplicates it. To duplicate lists, arrays or hashes, pass them in by reference, e.g.</p>

<pre>    my $copy = clone (\@array);
    # or
    my %copy = %{ clone (\%hash) };
</pre> <h2>EXAMPLES</h2> <h3>Cloning Blessed Objects</h3>
<pre>    package Person;
    sub new {
        my ($class, $name) = @_;
        bless { name =&gt; $name, friends =&gt; [] }, $class;
    }
    package main;
    use Clone 'clone';
    my $person = Person-&gt;new('Alice');
    my $clone = clone($person);
    # $clone is a separate object with the same data
    push @{$person-&gt;{friends}}, 'Bob';
    print scalar @{$clone-&gt;{friends}};  # 0
</pre> <h3>Handling Circular References</h3>
<p>Clone properly handles circular references, preventing infinite loops:</p>

<pre>    my $a = { name =&gt; 'A' };
    my $b = { name =&gt; 'B', ref =&gt; $a };
    $a-&gt;{ref} = $b;  # circular reference
    my $clone = clone($a);
    # Circular structure is preserved in the clone
</pre> <h3>Cloning Weakened References</h3>
<pre>    use Scalar::Util 'weaken';
    my $obj = { data =&gt; 'important' };
    my $container = { strong =&gt; $obj, weak =&gt; $obj };
    weaken($container-&gt;{weak});
    my $clone = clone($container);
    # Both strong and weak references are preserved correctly
</pre> <h3>Cloning Tied Variables</h3>
<pre>    use Tie::Hash;
    tie my %hash, 'Tie::StdHash';
    %hash = (a =&gt; 1, b =&gt; 2);
    my $clone = clone(\%hash);
    # The tied behavior is preserved in the clone
</pre> <h2>LIMITATIONS</h2>
<ul> <li>Maximum Recursion Depth <p>Clone uses a recursion depth counter to prevent stack overflow. The default limit is 4000 rdepth units on Linux/macOS and 2000 on Windows/Cygwin. Each nesting level consumes approximately 2 rdepth units, so the effective limits are roughly 2000 nesting levels on Linux/macOS and 1000 on Windows/Cygwin.</p> <p>For arrays, exceeding the limit triggers an iterative fallback that avoids stack overflow. For other reference types (hashes, scalars), exceeding the limit produces a warning and a shallow copy.</p> <p>You can override the depth limit by passing it as the second argument to clone():</p>  <pre>    my $copy = clone($data, 8000);  # allow deeper recursion
    </pre> </li> <li>Filehandles and IO Objects <p>Filehandles and IO objects are cloned, but the underlying file descriptor is shared. Both the original and cloned filehandle will refer to the same file position. For DBI database handles and similar objects, Clone attempts to handle them safely, but behavior may vary depending on the object type.</p> </li> <li>Code References <p>Code references (subroutines) are cloned by reference, not by value. The cloned coderef points to the same subroutine as the original.</p> </li> <li>Thread Safety <p>Clone is not explicitly thread-safe. Use appropriate synchronization when cloning data structures across threads.</p> </li>
</ul> <h2>PERFORMANCE</h2>
<p>Clone is implemented in C using Perl's XS interface, making it very fast for most use cases.</p>
<dl> 
<dt>•</dt> 
<dd>When to use Clone <p>Clone is optimized for speed and works best with:</p> </dd>
</dl> <ul> <li>Shallow to medium-depth structures (3 levels or fewer)</li> <li>Data structures that need fast cloning in hot code paths</li> <li>Structures containing blessed objects and tied variables</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>When to use Storable::dclone <p>Storable's dclone() may be faster for:</p> </dd>
</dl> <ul> <li>Very deep structures (4+ levels)</li> <li>When you need serialization features</li>
</ul> 
<p>Benchmarking your specific use case is recommended for performance-critical applications.</p> <h2>CAVEATS</h2>
<ul> <li>Cloned objects are deep copies <p>Changes to the clone do not affect the original, and vice versa. This includes nested references and objects.</p> </li> <li>Object internals <p>While Clone handles most blessed objects correctly, objects with XS components or complex internal state may not clone as expected. Test thoroughly with your specific object types.</p> </li> <li>Memory usage <p>Cloning large data structures creates a complete copy in memory. Ensure you have sufficient memory available.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>Storable's dclone() is a flexible solution for cloning variables, albeit slower for average-sized data structures. Simple and naive benchmarks show that Clone is faster for data structures with 3 or fewer levels, while dclone() can be faster for structures 4 or more levels deep.</p>
<p>Other modules that may be of interest:</p>
<p>Clone::PP - Pure Perl implementation of Clone</p>
<p>Scalar::Util - For weaken() and other scalar utilities</p>
<p>Data::Dumper - For debugging and inspecting data structures</p> <h2>SUPPORT</h2>
<ul> <li>Bug Reports and Feature Requests <p>Please report bugs on GitHub: &lt;https://github.com/garu/Clone/issues&gt;</p> </li> <li>Source Code <p>The source code is available on GitHub: &lt;https://github.com/garu/Clone&gt;</p> </li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2026 Ray Finch. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Ray Finch &quot;&lt;rdf@cpan.org&gt;&quot;</p>
<p>Breno G. de Oliveira &quot;&lt;garu@cpan.org&gt;&quot;, Nicolas Rochelemagne &quot;&lt;atoomic@cpan.org&gt;&quot; and Florian Ragwitz &quot;&lt;rafl@debian.org&gt;&quot; perform routine maintenance releases since 2012.</p>
