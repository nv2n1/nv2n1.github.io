---
title: "Test::LeakTrace(3)"
name: "test-leaktrace"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-leaktrace/"
description: "Test::LeakTrace – Traces memory leaks"
---

<p>Test::LeakTrace – Traces memory leaks</p> <h2>VERSION</h2>
<p>This document describes Test::LeakTrace version 0.17.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::LeakTrace;
    # simple report
    leaktrace{
        # ...
    };
    # verbose output
    leaktrace{
        # ...
    } -verbose;
    # with callback
    leaktrace{
        # ...
    } sub {
        my($ref, $file, $line) = @_;
        warn "leaked $ref from $file line\n";
    };
    my @refs = leaked_refs{
        # ...
    };
    my @info = leaked_info{
        # ...
    };
    my $count = leaked_count{
        # ...
    };
    # standard test interface
    use Test::LeakTrace;
    no_leaks_ok{
        # ...
    } 'no memory leaks';
    leaks_cmp_ok{
        # ...
    } '&lt;', 10;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Test::LeakTrace&quot; provides several functions that trace memory leaks. This module scans arenas, the memory allocation system, so it can detect any leaked SVs in given blocks.</p>
<p><b>Leaked SVs</b> are SVs which are not released after the end of the scope they have been created. These SVs include global variables and internal caches. For example, if you call a method in a tracing block, perl might prepare a cache for the method. Thus, to trace true leaks, no_leaks_ok() and leaks_cmp_ok() executes a block more than once.</p> <h2>INTERFACE</h2> <h3>Exported functions</h3>
<p><i>&quot;leaked_info { BLOCK }&quot;</i><i></i></p>
<p>Executes <i>BLOCK</i> and returns a list of leaked SVs and places where the SVs come from, i.e. &quot;[$ref, $file, $line]&quot;.</p>
<p><i>&quot;leaked_refs { BLOCK }&quot;</i><i></i></p>
<p>Executes <i>BLOCK</i> and returns a list of leaked SVs.</p>
<p><i>&quot;leaked_count { BLOCK }&quot;</i><i></i></p>
<p>Executes <i>BLOCK</i> and returns the number of leaked SVs.</p>
<p><i>&quot;leaktrace { BLOCK } ?($mode | \&amp;callback)&quot;</i><i></i></p>
<p>Executes <i>BLOCK</i> and reports leaked SVs to *STDERR.</p>
<p>Defined <i>$mode</i><i></i>s are:</p>
<dl> 
<dt>-simple</dt> 
<dd>Default. Reports the leaked SV identity (type and address), file name and line number.</dd> 
<dt>-sv_dump</dt> 
<dd>In addition to <b>-simple</b>, dumps the sv content using sv_dump(), which also implements Devel::Peek::Dump().</dd> 
<dt>-lines</dt> 
<dd>In addition to <b>-simple</b>, prints suspicious source lines.</dd> 
<dt>-verbose</dt> 
<dd>Both <b>-sv_dump</b> and <b>-lines</b>.</dd>
</dl>
<p><i>&quot;no_leaks_ok { BLOCK } ?$description&quot;</i><i></i></p>
<p>Tests that <i>BLOCK</i> does not leaks SVs. This is a test function using &quot;Test::Builder&quot;.</p>
<p>Note that <i>BLOCK</i> is called more than once. This is because <i>BLOCK</i> might prepare caches which are not memory leaks.</p>
<p><i>&quot;leaks_cmp_ok { BLOCK } $cmp_op, $number, ?$description&quot;</i><i></i></p>
<p>Tests that <i>BLOCK</i> leaks a specific number of SVs. This is a test function using &quot;Test::Builder&quot;.</p>
<p>Note that <i>BLOCK</i> is called more than once. This is because <i>BLOCK</i> might prepare caches which are not memory leaks.</p>
<p><i>count_sv()</i><i></i></p>
<p>Counts all the SVs in the arena.</p> <h3>Script interface</h3>
<p>Like &quot;Devel::LeakTrace&quot; &quot;Test::LeakTrace::Script&quot; is provided for whole scripts.</p>
<p>The arguments of &quot;use Test::LeakTrace::Script&quot; directive is the same as leaktrace().</p>

<pre>    $ TEST_LEAKTRACE=-sv_dump perl -MTest::LeakTrace::Script script.pl
    $ perl -MTest::LeakTrace::Script=-verbose script.pl
    #!perl
    # ...
    use Test::LeakTrace::Script sub{
        my($ref, $file, $line) = @_;
        # ...
    };
    # ...
</pre> <h2>EXAMPLES</h2> <h3>Testing modules</h3>
<p>Here is a test script template that checks memory leaks.</p>

<pre>    #!perl -w
    use strict;
    use constant HAS_LEAKTRACE =&gt; eval{ require Test::LeakTrace };
    use Test::More HAS_LEAKTRACE ? (tests =&gt; 1) : (skip_all =&gt; 'require Test::LeakTrace');
    use Test::LeakTrace;
    use Some::Module;
    leaks_cmp_ok{
        my $o = Some::Module-&gt;new();
        $o-&gt;something();
        $o-&gt;something_else();
    } '&lt;', 1;
</pre> <h2>DEPENDENCIES</h2>
<p>Perl 5.8.1 or later, and a C compiler.</p> <h2>CAVEATS</h2>
<p>&quot;Test::LeakTrace&quot; does not work with &quot;Devel::Cover&quot; and modules which install their own &quot;runops&quot; routines, or the perl executor. So if the test functions of this module detect strange &quot;runops&quot; routines, they do nothing and report okay.</p> <h2>BUGS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to the author.</p> <h2>SEE ALSO</h2>
<p>Devel::LeakTrace.</p>
<p>Devel::LeakTrace::Fast.</p>
<p>Test::TraceObject.</p>
<p>Test::Weak.</p>
<p>For guts:</p>
<p>perlguts.</p>
<p>perlhack.</p>
<p><i>sv.c</i>.</p> <h2>AUTHOR</h2>
<p>Goro Fuji(gfx) &lt;gfuji(at)cpan.org&gt;.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2009-2010, Goro Fuji(gfx). All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
