---
title: "Test::Memory::Cycle(3)"
name: "test-memory-cycle"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-memory-cycle/"
description: "Test::Memory::Cycle – Check for memory leaks and circular memory references"
---

<p>Test::Memory::Cycle – Check for memory leaks and circular memory references</p> <h2>VERSION</h2>
<p>Version 1.06</p> <h2>SYNOPSIS</h2>
<p>Perl's garbage collection has one big problem: Circular references can't get cleaned up. A circular reference can be as simple as two references that refer to each other:</p><pre><code>    my $mom = {
        name =&gt; "Marilyn Lester",
    };
    my $me = {
        name =&gt; "Andy Lester",
        mother =&gt; $mom,
    };
    $mom-&gt;{son} = $me;</code></pre><p>"Test::Memory::Cycle" is built on top of "Devel::Cycle" to give you an easy way to check for these circular references.</p><pre><code>    use Test::Memory::Cycle;
    my $object = new MyObject;
    # Do stuff with the object.
    memory_cycle_ok( $object );</code></pre><p>You can also use "memory_cycle_exists()" to make sure that you have a cycle where you expect to have one.</p><h2>FUNCTIONS</h2> <h3>&quot;memory_cycle_ok( <i>$reference</i>, <i>$msg</i> )&quot;</h3>
<p>Checks that <i></i><i>$reference</i><i></i> doesn't have any circular memory references.</p> <h3>&quot;memory_cycle_exists( <i>$reference</i>, <i>$msg</i> )&quot;</h3>
<p>Checks that <i></i><i>$reference</i><i></i> <b>does</b> have any circular memory references.</p> <h3>&quot;weakened_memory_cycle_ok( <i>$reference</i>, <i>$msg</i> )&quot;</h3>
<p>Checks that <i></i><i>$reference</i><i></i> doesn't have any circular memory references, but unlike &quot;memory_cycle_ok&quot; this will also check for weakened cycles produced with Scalar::Util's &quot;weaken&quot;.</p> <h3>&quot;weakened_memory_cycle_exists( <i>$reference</i>, <i>$msg</i> )&quot;</h3>
<p>Checks that <i></i><i>$reference</i><i></i> <b>does</b> have any circular memory references, but unlike &quot;memory_cycle_exists&quot; this will also check for weakened cycles produced with Scalar::Util's &quot;weaken&quot;.</p> <h2>AUTHOR</h2>
<p>Written by Andy Lester, &quot;&lt;andy @ petdance.com&gt;&quot;.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-test-memory-cycle at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-Memory-Cycle&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Test::Memory::Cycle
</pre>
<p>You can also look for information at:</p>
<ul> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Test-Memory-Cycle&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Test-Memory-Cycle&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Test-Memory-Cycle&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Test-Memory-Cycle&gt;</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to the contributions of Stevan Little, and to Lincoln Stein for writing Devel::Cycle.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2016 Andy Lester.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the Artistic License v2.0.</p>
<p>See http://www.perlfoundation.org/artistic_license_2_0 or the LICENSE file that comes with the Test::Memory::Cycle distribution.</p>
