---
title: "Test::Roo(3)"
name: "test-roo"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-roo/"
description: "Test::Roo – Composable, reusable tests with roles and Moo"
---

<p>Test::Roo – Composable, reusable tests with roles and Moo</p> <h2>VERSION</h2>
<p>version 1.004</p> <h2>SYNOPSIS</h2>
<p>Define test behaviors and required fixtures in a role:</p><pre><code>    # t/lib/ObjectCreation.pm
    package ObjectCreation;
    use Test::Roo::Role;    # loads Moo::Role and Test::More
    requires 'class';       # we need this fixture
    test 'object creation' =&gt; sub {
        my $self = shift;
        require_ok( $self-&gt;class );
        my $obj  = new_ok( $self-&gt;class );
    };
    1;</code></pre><p>Provide fixtures and run tests from the .t file:</p><pre><code>    # t/test.t
    use Test::Roo; # loads Moo and Test::More
    use lib 't/lib';
    # provide the fixture
    has class =&gt; (
        is      =&gt; 'ro',
        default =&gt; sub { "Digest::MD5" },
    );
    # specify behaviors to test
    with 'ObjectCreation';
    # give our subtests a pretty label
    sub _build_description { "Testing " . shift-&gt;class }
    # run the test with default fixture
    run_me;
    # run the test with different fixture
    run_me( { class =&gt; "Digest::SHA1" } );
    done_testing;</code></pre><p>Result:</p><pre><code>    $ prove -lv t
    t/test.t ..
            ok 1 - require Digest::MD5;
            ok 2 - The object isa Digest::MD5
            1..2
        ok 1 - object creation
        1..1
    ok 1 - Testing Digest::MD5
            ok 1 - require Digest::SHA1;
            ok 2 - The object isa Digest::SHA1
            1..2
        ok 1 - object creation
        1..1
    ok 2 - Testing Digest::SHA1
    1..2
    ok
    All tests successful.
    Files=1, Tests=2,  0 wallclock secs ( 0.02 usr  0.01 sys +  0.06 cusr  0.00 csys =  0.09 CPU)
    Result: PASS</code></pre><h2>DESCRIPTION</h2>
<p>This module allows you to compose Test::More tests from roles. It is inspired by the excellent Test::Routine module, but uses Moo instead of Moose. This gives most of the benefits without the need for Moose as a test dependency.</p>
<p>Test files are Moo classes. You can define any needed test fixtures as Moo attributes. You define tests as method modifiers -- similar in concept to &quot;subtest&quot; in Test::More, but your test method will be passed the test object for access to fixture attributes. You may compose any Moo::Role into your test to define attributes, require particular methods, or define tests.</p>
<p>This means that you can isolate test <i>behaviors</i> into roles which require certain test <i>fixtures</i> in order to run. Your main test file will provide the fixtures and compose the roles to run. This makes it easy to reuse test behaviors.</p>
<p>For example, if you are creating tests for Awesome::Module, you could create the test behaviors as Awesome::Module::Test::Role and distribute it with your module. If another distribution subclasses Awesome::Module, it can compose the Awesome::Module::Test::Role behavior for its own tests.</p>
<p>No more copying and pasting tests from a super class! Superclasses define and share their tests. Subclasses provide their own fixtures and run the tests.</p> <h2>USAGE</h2>
<p>Importing Test::Roo also loads Moo (which gives you strictures with fatal warnings and other goodies) and makes the current package a subclass of Test::Roo::Class.</p>
<p>Importing also loads Test::More. No test plan is used. The &quot;done_testing&quot; function must be used at the end of every test file. Any import arguments are passed through to Test::More's &quot;import&quot; method.</p>
<p>See also Test::Roo::Role for test role usage.</p> <h3>Creating fixtures</h3>
<p>You can create fixtures with normal Moo syntax. You can even make them lazy if you want:</p>

<pre>    has fixture =&gt; (
        is =&gt; 'lazy'
    );
    sub _build_fixture { ... }
</pre>
<p>This becomes really useful with Test::Roo::Role. A role could define the attribute and require the builder method to be provided by the main test class.</p> <h3>Composing test roles</h3>
<p>You can use roles to define units of test behavior and then compose them into your test class using the &quot;with&quot; function. Test roles may define attributes, declare tests, require certain methods and anything else you can regularly do with roles.</p>

<pre>    use Test::Roo;
    with 'MyTestRole1', 'MyTestRole2';
</pre>
<p>See Test::Roo::Role and the Test::Roo::Cookbook for details and examples.</p> <h3>Setup and teardown</h3>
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
</pre> <h3>Running tests</h3>
<p>The simplest way to use Test::Roo with a single <i>.t</i> file is to let the &quot;main&quot; package be the test class and call &quot;run_me&quot; in it:</p>

<pre>    # t/test.t
    use Test::Roo; # loads Moo and Test::More
    has class =&gt; (
        is      =&gt; 'ro',
        default =&gt; sub { &quot;Digest::MD5&quot; },
    );
    test 'load class' =&gt; sub {
        my $self = shift;
        require_ok( $self-&gt;class );
    }
    run_me;
    done_testing;
</pre>
<p>Calling &quot;run_me(@args)&quot; is equivalent to calling &quot;__PACKAGE__-&gt;run_tests(@args)&quot; and runs tests for the current package.</p>
<p>You may specify an optional description or hash reference of constructor arguments to customize the test object:</p>

<pre>    run_me( &quot;load MD5&quot; );
    run_me( { class =&gt; &quot;Digest::MD5&quot; } );
    run_me( &quot;load MD5&quot;, { class =&gt; &quot;Digest::MD5&quot; } );
</pre>
<p>See Test::Roo::Class for more about the &quot;run_tests&quot; method.</p>
<p>Alternatively, you can create a separate package (in the test file or in a separate <i>.pm</i> file) and run tests explicitly on that class.</p>

<pre>    # t/test.t
    package MyTest;
    use Test::Roo;
    use lib 't/lib';
    has class =&gt; (
        is       =&gt; 'ro',
        required =&gt; 1,
    );
    with 'MyTestRole';
    package main;
    use strictures;
    use Test::More;
    for my $c ( qw/Digest::MD5 Digest::SHA/ ) {
        MyTest-&gt;run_tests(&quot;Testing $c&quot;, { class =&gt; $c } );
    }
    done_testing;
</pre> <h2>EXPORTED FUNCTIONS</h2>
<p>Loading Test::Roo exports subroutines into the calling package to declare and run tests.</p> <h3>test</h3>
<pre>    test $label =&gt; sub { ... };
</pre>
<p>The &quot;test&quot; function adds a subtest. The code reference will be called with the test object as its only argument.</p>
<p>Tests are run in the order declared, so the order of tests from roles will depend on when they are composed relative to other test declarations.</p> <h3>top_test</h3>
<pre>    top_test $label =&gt; sub { ... };
</pre>
<p>The &quot;top_test&quot; function adds a &quot;top level&quot; test. Works exactly like &quot;test&quot; except it will not start a subtest. This is especially useful in very simple testing situations where the extra subtest level is just noise.</p>
<p>So for example the following test</p>

<pre>    # t/test.t
    use Test::Roo;
    has class =&gt; (
        is       =&gt; 'ro',
        required =&gt; 1,
    );
    top_test basic =&gt; sub {
        my $self = shift;
        require_ok($self-&gt;class);
        isa_ok($self-&gt;class-&gt;new, $self-&gt;class);
    };
    for my $c ( qw/Digest::MD5 Digest::SHA/ ) {
        run_me(&quot;Testing $c&quot;, { class =&gt; $c } );
    }
    done_testing;
</pre>
<p>produces the following TAP</p>

<pre>    t/test.t ..
        ok 1 - require Digest::MD5;
        ok 2 - The object isa Digest::MD5
        1..2
    ok 1 - Testing Digest::MD5
        ok 1 - require Digest::SHA1;
        ok 2 - The object isa Digest::SHA1
        1..2
    ok 2 - Testing Digest::SHA1
    1..2
    ok
    All tests successful.
    Files=1, Tests=2,  0 wallclock secs ( 0.02 usr  0.01 sys +  0.06 cusr  0.00 csys =  0.09 CPU)
    Result: PASS
</pre> <h3>run_me</h3>
<pre>    run_me;
    run_me( $description );
    run_me( $init_args   );
    run_me( $description, $init_args );
</pre>
<p>The &quot;run_me&quot; function calls the &quot;run_tests&quot; method on the current package and passes all arguments to that method. It takes a description and/or a hash reference of constructor arguments.</p> <h2>DIFFERENCES FROM TEST::ROUTINE</h2>
<p>While this module was inspired by Test::Routine, it is not a drop-in replacement. Here is an overview of major differences:</p>
<ul> <li>Test::Roo uses Moo; Test::Routine uses Moose</li> <li>Loading Test::Roo makes the importing package a class; in Test::Routine it becomes a role</li> <li>Loading Test::Roo loads Test::More; Test::Routine does not</li> <li>In Test::Roo, &quot;run_test&quot; is a method; in Test::Routine it is a function and takes arguments in a different order</li> <li>In Test::Roo, all role composition must be explicit using &quot;with&quot;; in Test::Routine, the &quot;run_tests&quot; command can also compose roles</li> <li>In Test::Roo, test blocks become method modifiers hooked on an empty method; in Test::Routine, they become methods run via introspection</li> <li>In Test::Roo, setup and teardown are done by modifying &quot;setup&quot; and &quot;teardown&quot; methods; in Test::Routine they are done by modifying &quot;run_test&quot;</li>
</ul> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/dagolden/Test-Roo/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/dagolden/Test-Roo&gt;</p>

<pre>  git clone https://github.com/dagolden/Test-Roo.git
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Arthur Axel 'fREW' Schmidt &lt;frioux@gmail.com&gt;</li> <li>Diab Jerius &lt;djerius@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
