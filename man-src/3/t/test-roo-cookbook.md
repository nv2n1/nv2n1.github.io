---
title: "Test::Roo::Cookbook(3)"
name: "test-roo-cookbook"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-roo-cookbook/"
description: "Test::Roo::Cookbook – Test::Roo examples"
---

<p>Test::Roo::Cookbook – Test::Roo examples</p> <h2>VERSION</h2>
<p>version 1.004</p> <h2>DESCRIPTION</h2>
<p>This file offers usage ideas and examples for Test::Roo.</p> <h2>ORGANIZING TEST CLASSES AND ROLES</h2> <h3>Self-contained test file</h3>
<p>A single test file could be used for simple tests where you want to use Moo attributes for fixtures that get used by test blocks.</p>
<p>Here is an example that requires a &quot;corpus&quot; attribute, stores lines from that file in the &quot;lines&quot; attribute and makes it available to all test blocks:</p>

<pre>    # examples/cookbook/single_file.t
    use Test::Roo;
    use MooX::Types::MooseLike::Base qw/ArrayRef/;
    use Path::Tiny;
    has corpus =&gt; (
        is       =&gt; 'ro',
        isa      =&gt; sub { -f shift },
        required =&gt; 1,
    );
    has lines =&gt; (
        is  =&gt; 'lazy',
        isa =&gt; ArrayRef,
    );
    sub _build_lines {
        my ($self) = @_;
        return [ map { lc } path( $self-&gt;corpus )-&gt;lines ];
    }
    test 'sorted' =&gt; sub {
        my $self = shift;
        is_deeply( $self-&gt;lines, [ sort @{$self-&gt;lines} ], &quot;alphabetized&quot;);
    };
    test 'a to z' =&gt; sub {
        my $self = shift;
        my %letters = map { substr($_,0,1) =&gt; 1 } @{ $self-&gt;lines };
        is_deeply( [sort keys %letters], [&quot;a&quot; .. &quot;z&quot;], &quot;all letters found&quot; );
    };
    run_me( { corpus =&gt; &quot;/usr/share/dict/words&quot; } );
    # ... test other corpuses ...
    done_testing;
</pre> <h3>Standalone test class</h3>
<p>You don't have to put the test class into the <i>.t</i> file. It's just a class.</p>
<p>Here is the same corpus checking example as before, but now as a class:</p>

<pre>    # examples/cookbook/lib/CorpusCheck.pm
    package CorpusCheck;
    use Test::Roo;
    use MooX::Types::MooseLike::Base qw/ArrayRef/;
    use Path::Tiny;
    has corpus =&gt; (
        is       =&gt; 'ro',
        isa      =&gt; sub { -f shift },
        required =&gt; 1,
    );
    has lines =&gt; (
        is  =&gt; 'lazy',
        isa =&gt; ArrayRef,
    );
    sub _build_lines {
        my ($self) = @_;
        return [ map { lc } path( $self-&gt;corpus )-&gt;lines ];
    }
    test 'sorted' =&gt; sub {
        my $self = shift;
        is_deeply( $self-&gt;lines, [ sort @{$self-&gt;lines} ], &quot;alphabetized&quot;);
    };
    test 'a to z' =&gt; sub {
        my $self = shift;
        my %letters = map { substr($_,0,1) =&gt; 1 } @{ $self-&gt;lines };
        is_deeply( [sort keys %letters], [&quot;a&quot; .. &quot;z&quot;], &quot;all letters found&quot; );
    };
    1;
</pre>
<p>Running it from a <i>.t</i> file doesn't even need Test::Roo:</p>

<pre>    # examples/cookbook/standalone.t
    use strictures;
    use Test::More;
    use lib 'lib';
    use CorpusCheck;
    CorpusCheck-&gt;run_tests({ corpus =&gt; &quot;/usr/share/dict/words&quot; });
    done_testing;
</pre> <h3>Standalone Test Roles</h3>
<p>The real power of Test::Roo is decomposing test behaviors into roles that can be reused.</p>
<p>Imagine we want to test a file-finder module like Path::Iterator::Rule. We could put tests for it into a role, then run the tests from a file that composes that role. For example, here would be the test file:</p>

<pre>    # examples/cookbook/test-pir.pl
    use Test::Roo;
    use lib 'lib';
    with 'IteratorTest';
    run_me(
        {
            iterator_class =&gt; 'Path::Iterator::Rule',
            result_type    =&gt; '',
        }
    );
    done_testing;
</pre>
<p>Then in the distribution for Path::Class::Rule, the same role could be tested with a test file like this:</p>

<pre>    # examples/cookbook/test-pcr.pl
    use Test::Roo;
    use lib 'lib';
    with 'IteratorTest';
    run_me(
        {
            iterator_class =&gt; 'Path::Class::Rule',
            result_type    =&gt; 'Path::Class::Entity',
        },
    );
    done_testing;
</pre>
<p>What is the common role that they are consuming? It sets up a test directory, creates files and runs tests:</p>

<pre>    # examples/cookbook/lib/IteratorTest.pm
    package IteratorTest;
    use Test::Roo::Role;
    use MooX::Types::MooseLike::Base qw/:all/;
    use Class::Load qw/load_class/;
    use Path::Tiny;
    has [qw/iterator_class result_type/] =&gt; (
        is       =&gt; 'ro',
        isa      =&gt; Str,
        required =&gt; 1,
    );
    has test_files =&gt; (
        is      =&gt; 'ro',
        isa     =&gt; ArrayRef,
        default =&gt; sub {
            return [
                qw(
                aaaa
                bbbb
                cccc/dddd
                eeee/ffff/gggg
                )
            ];
        },
    );
    has tempdir =&gt; (
        is  =&gt; 'lazy',
        isa =&gt; InstanceOf ['Path::Tiny']
    );
    has rule_object =&gt; (
        is      =&gt; 'lazy',
        isa     =&gt; Object,
        clearer =&gt; 1,
    );
    sub _build_description { return shift-&gt;iterator_class }
    sub _build_tempdir {
        my ($self) = @_;
        my $dir = Path::Tiny-&gt;tempdir;
        $dir-&gt;child($_)-&gt;touchpath for @{ $self-&gt;test_files };
        return $dir;
    }
    sub _build_rule_object {
        my ($self) = @_;
        load_class( $self-&gt;iterator_class );
        return $self-&gt;iterator_class-&gt;new;
    }
    sub test_result_type {
        my ( $self, $file ) = @_;
        if ( my $type = $self-&gt;result_type ) {
            isa_ok( $file, $type, $file );
        }
        else {
            is( ref($file), '', &quot;$file is string&quot; );
        }
    }
    test 'find files' =&gt; sub {
        my $self = shift;
        $self-&gt;clear_rule_object; # make sure have a new one each time
        $self-&gt;tempdir;
        my $rule = $self-&gt;rule_object;
        my @files = $rule-&gt;file-&gt;all( $self-&gt;tempdir, { relative =&gt; 1 } );
        is_deeply( \@files, $self-&gt;test_files, &quot;correct list of files&quot; )
        or diag explain \@files;
        $self-&gt;test_result_type($_) for @files;
    };
    # ... more tests ...
    1;
</pre> <h2>CREATING AND MANAGING FIXTURES</h2> <h3>Skipping all tests</h3>
<p>If you need to skip all tests in the <i>.t</i> file because some prerequisite isn't available or some fixture couldn't be built, use a &quot;BUILD&quot; method and call &quot;plan skip_all =&gt; $reason&quot;.</p>

<pre>    use Class::Load qw/try_load_class/;
    has fixture =&gt; (
        is =&gt; 'lazy',
    );
    sub _build_fixture {
        # ... something that might die if unavailable ...
    }
    sub BUILD {
        my ($self) = @_;
        try_load_class('Class::Name')
            or plan skip_all =&gt; &quot;Class::Name required to run these tests&quot;;
        eval { $self-&gt;fixture }
            or plan skip_all =&gt; &quot;Couldn't build fixture&quot;;
    }
</pre> <h3>Setting a test description</h3>
<p>You can override &quot;_build_description&quot; to create a test description based on other attributes. For example, the &quot;IteratorTest&quot; package earlier had these lines:</p>

<pre>    has [qw/iterator_class result_type/] =&gt; (
        is       =&gt; 'ro',
        isa      =&gt; Str,
        required =&gt; 1,
    );
    sub _build_description { return shift-&gt;iterator_class }
</pre>
<p>The &quot;iterator_class&quot; attribute is required and then the description is set to it. Or, there could be a more verbose description:</p>

<pre>    sub _build_description {
        my $name = shift-&gt;iterator_class;
        return &quot;Testing the $name class&quot;
    }
</pre> <h3>Requiring a builder</h3>
<p>A test role can specify a lazy attribute and then require the consuming class to provide a builder for it.</p>
<p>In the test role:</p>

<pre>    has fixture =&gt; (
        is =&gt; 'lazy',
    );
    requires '_build_fixture';
</pre>
<p>In the consuming class:</p>

<pre>    sub _build_fixture { ... }
</pre> <h3>Clearing fixtures</h3>
<p>If a fixture has a clearer method, it can be easily reset during testing. This works really well with lazy attributes which get regenerated on demand.</p>

<pre>    has fixture =&gt; (
        is =&gt; 'lazy',
        clearer =&gt; 1,
    );
    test &quot;some test&quot; =&gt; sub {
        my $self = shift;
        $self-&gt;clear_fixture;
        ...
    };
</pre> <h2>MODIFIERS FOR SETUP AND TEARDOWN</h2> <h3>Setting up a fixture before testing</h3>
<p>When you need to do some extra work to set up a fixture, you can put a method modifier on the &quot;setup&quot; method. In some cases, this is more intuitive than doing all the work in an attribute builder.</p>
<p>Here is an example that creates an SQLite table before any tests are run and cleans up afterwards:</p>

<pre>    # example/cookbook/sqlite.t
    use Test::Roo;
    use DBI;
    use Path::Tiny;
    has tempdir =&gt; (
        is      =&gt; 'ro',
        clearer =&gt; 1,
        default =&gt; sub { Path::Tiny-&gt;tempdir },
    );
    has dbfile =&gt; (
        is      =&gt; 'lazy',
        default =&gt; sub { shift-&gt;tempdir-&gt;child('test.sqlite3') },
    );
    has dbh =&gt; ( is =&gt; 'lazy', );
    sub _build_dbh {
        my $self = shift;
        DBI-&gt;connect(
            &quot;dbi:SQLite:dbname=&quot; . $self-&gt;dbfile, { RaiseError =&gt; 1 }
        );
    }
    before 'setup' =&gt; sub {
        my $self = shift;
        $self-&gt;dbh-&gt;do(&quot;CREATE TABLE f (f1, f2, f3)&quot;);
    };
    after 'teardown' =&gt; sub { shift-&gt;clear_tempdir };
    test 'first' =&gt; sub {
        my $self = shift;
        my $dbh  = $self-&gt;dbh;
        my $sth  = $dbh-&gt;prepare(&quot;INSERT INTO f(f1,f2,f3) VALUES (?,?,?)&quot;);
        ok( $sth-&gt;execute( &quot;one&quot;, &quot;two&quot;, &quot;three&quot; ), &quot;inserted data&quot; );
        my $got = $dbh-&gt;selectrow_arrayref(&quot;SELECT * FROM f&quot;);
        is_deeply( $got, [qw/one two three/], &quot;read data&quot; );
    };
    run_me;
    done_testing;
</pre> <h3>Running tests during setup and teardown</h3>
<p>You can run any tests you like during setup or teardown. The previous example could have written the setup and teardown hooks like this:</p>

<pre>    before 'setup' =&gt; sub {
        my $self = shift;
        ok( ! -f $self-&gt;dbfile, &quot;test database file not created&quot; );
        ok( $self-&gt;dbh-&gt;do(&quot;CREATE TABLE f (f1, f2, f3)&quot;), &quot;created table&quot;);
        ok( -f $self-&gt;dbfile, &quot;test database file exists&quot; );
    };
    after 'teardown' =&gt; sub {
        my $self = shift;
        my $dir = $self-&gt;tempdir;
        $self-&gt;clear_tempdir;
        ok( ! -f $dir, &quot;tempdir cleaned up&quot;);
    };
</pre> <h2>MODIFIERS ON TESTS</h2> <h3>Global modifiers with &quot;each_test&quot;</h3>
<p>Modifying &quot;each_test&quot; triggers methods before or after <b>every</b> test block defined with the &quot;test&quot; function. Because this affects all tests, whether from the test class or composed from roles, it needs to be used thoughtfully.</p>
<p>Here is an example that ensures that every test block is run in its own separate temporary directory.</p>

<pre>    # examples/cookbook/with_tempd.t
    use Test::Roo;
    use File::pushd qw/tempd/;
    use Cwd qw/getcwd/;
    has tempdir =&gt; (
        is =&gt; 'lazy',
        isa =&gt; sub { shift-&gt;isa('File::pushd') },
        clearer =&gt; 1,
    );
    # tempd changes directory until the object is destroyed
    # and the fixture caches the object until cleared
    sub _build_tempdir { return tempd() }
    # building attribute will change to temp directory
    before each_test =&gt; sub { shift-&gt;tempdir };
    # clearing attribute will change to original directory
    after each_test =&gt; sub { shift-&gt;clear_tempdir };
    # do stuff in a temp directory
    test 'first test' =&gt; sub {
        my $self = shift;
        is( $self-&gt;tempdir, getcwd(), &quot;cwd is &quot; . $self-&gt;tempdir );
        # ... more tests ...
    };
    # do stuff in a separate, fresh temp directory
    test 'second test' =&gt; sub {
        my $self = shift;
        is( $self-&gt;tempdir, getcwd(), &quot;cwd is &quot; . $self-&gt;tempdir );
        # ... more tests ...
    };
    run_me;
    done_testing;
</pre> <h3>Individual test modifiers</h3>
<p>If you want to have method modifiers on an individual test, put your Test::More tests in a method, add modifiers to that method, and use &quot;test&quot; to invoke it.</p>

<pre>    # examples/cookbook/hookable_test.t
    use Test::Roo;
    has counter =&gt; ( is =&gt; 'rw', default =&gt; sub { 0 } );
    sub is_positive {
        my $self = shift;
        ok( $self-&gt;counter &gt; 0, &quot;counter is positive&quot; );
    }
    before is_positive =&gt; sub { shift-&gt;counter( 1 ) };
    test 'hookable' =&gt; sub { shift-&gt;is_positive };
    run_me;
    done_testing;
</pre> <h3>Wrapping tests</h3>
<p>As a middle ground between global and individual modifiers, if you need to call some code repeatedly for some, but not all all tests, you can create a custom test function. This might make sense for only a few tests, but could be helpful if there are many that need similar behavior, but you can't make it global by modifying &quot;each_test&quot;.</p>
<p>The following example clears the fixture before tests defined with the &quot;fresh_test&quot; function.</p>

<pre>    # examples/cookbook/wrapped.t
    use strict;
    use Test::Roo;
    has fixture =&gt; (
        is =&gt; 'rw',
        lazy =&gt; 1,
        builder =&gt; 1,
        clearer =&gt; 1,
    );
    sub _build_fixture { &quot;Hello World&quot; }
    sub fresh_test {
        my ($name, $code) = @_;
        test $name, sub {
            my $self = shift;
            $self-&gt;clear_fixture;
            $code-&gt;($self);
        };
    }
    fresh_test 'first' =&gt; sub {
        my $self = shift;
        is ( $self-&gt;fixture, 'Hello World', &quot;fixture has default&quot; );
        $self-&gt;fixture(&quot;Goodbye World&quot;);
    };
    fresh_test 'second' =&gt; sub {
        my $self = shift;
        is ( $self-&gt;fixture, 'Hello World', &quot;fixture has default&quot; );
    };
    run_me;
    done_testing;
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
