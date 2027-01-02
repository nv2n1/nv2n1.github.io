---
title: "Test::Roo::Role(3)"
name: "test-roo-role"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-roo-role/"
description: "Test::Roo::Role – Composable role for Test::Roo"
---

<p>Test::Roo::Role – Composable role for Test::Roo</p> <h2>VERSION</h2>
<p>version 1.004</p> <h2>SYNOPSIS</h2>
<p>A testing role:</p><pre><code>    # t/lib/MyTestRole.pm
    package MyTestRole;
    use Test::Roo::Role; # loads Moo::Role and Test::More
    requires 'class';
    test 'object creation' =&gt; sub {
        my $self = shift;
        require_ok( $self-&gt;class );
        my $obj  = new_ok( $self-&gt;class );
    };
    1;</code></pre><h2>DESCRIPTION</h2>
<p>This module defines test behaviors as a Moo::Role.</p> <h2>USAGE</h2>
<p>Importing Test::Roo::Role also loads Moo::Role (which gives you strictures with fatal warnings and other goodies).</p>
<p>Importing also loads Test::More. Any import arguments are passed through to Test::More's &quot;import&quot; method.</p> <h3>Creating and requiring fixtures</h3>
<p>You can create fixtures with normal Moo syntax. You can even make them lazy if you want and require the composing class to provide the builder:</p>

<pre>    has fixture =&gt; (
        is =&gt; 'lazy'
    );
    requires '_build_fixture';
</pre>
<p>Because this is a Moo::Role, you can require any method you like, not just builders.</p>
<p>See Moo::Role and Role::Tiny for everything you can do with roles.</p> <h3>Setup and teardown</h3>
<p>You can add method modifiers around the &quot;setup&quot; and &quot;teardown&quot; methods and these will be run before tests begin and after tests finish (respectively).</p>

<pre>    before  setup     =&gt; sub { ... };
    after   teardown  =&gt; sub { ... };
</pre>
<p>You can also add method modifiers around &quot;each_test&quot;, which will be run before and after <b>every</b> individual test. You could use these to prepare or reset a fixture.</p>

<pre>    has fixture =&gt; ( is =&gt; 'lazy, clearer =&gt; 1, predicate =&gt; 1 );
    after  each_test =&gt; sub { shift-&gt;clear_fixture };
</pre>
<p>Roles may also modify &quot;setup&quot;, &quot;teardown&quot;, and &quot;each_test&quot;, so the order that modifiers will be called will depend on when roles are composed. Be careful with &quot;each_test&quot;, though, because the global effect may make composition more fragile.</p>
<p>You can call test functions in modifiers. For example, you could confirm that something has been set up or cleaned up.</p>

<pre>    before each_test =&gt; sub { ok( ! shift-&gt;has_fixture ) };
</pre> <h2>EXPORTED FUNCTIONS</h2>
<p>Loading Test::Roo::Role exports a single subroutine into the calling package to declare tests.</p> <h3>test</h3>
<pre>    test $label =&gt; sub { ... };
</pre>
<p>The &quot;test&quot; function adds a subtest. The code reference will be called with the test object as its only argument.</p>
<p>Tests are run in the order declared, so the order of tests from roles will depend on when they are composed relative to other test declarations.</p> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
