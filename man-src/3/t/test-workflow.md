---
title: "Test::Workflow(3)"
name: "test-workflow"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-workflow/"
description: "Test::Workflow – Provide test grouping, reusability, and structuring such as RSPEC and cases."
---

<p>Test::Workflow – Provide test grouping, reusability, and structuring such as RSPEC and cases.</p> <h2>DESCRIPTION</h2>
<p>Test::Workflow provides tools for grouping and structuring tests. There is also a facility to write re-usable tests. Test::Workflow test files define classes. Tests within the files are defined as a type of method.</p>
<p>Test::Workflow provides an RSPEC implementation. This implementation includes &quot;describe&quot; blocks, &quot;it&quot; blocks, as well as &quot;before_each&quot;, &quot;before_all&quot;, &quot;after_each&quot;, &quot;after_all&quot;. There are even two new types: &quot;around_each&quot; and &quot;around_all&quot;.</p>
<p>Test::Workflow provides a cases workflow. This workflow allows you to create multiple cases, and multiple tests. Each test will be run under each case. This allows you to write a test that should pass under multiple conditions, then write a case that builds that specific condition.</p>
<p>Test::Workflow provides a way to 'inherit' tests. You can write classes that use Test::Workflow, and define test groups, but not run them. These classes can then be imported into as many test classes as you want. This is achieved with the &quot;with_tests&quot; function.</p>
<p>Test::Workflow gives you control over the order in which test groups will be run. You can use the predefined 'random', 'ordered', or 'sort' settings. You may also provide your own ordering function. This is achieved using the &quot;test_sort&quot; function.</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyTest;
    use strict;
    use warnings;
    use Test::More;
    use Test::Workflow;
    with_tests qw/ Test::TemplateA Test::TemplateB /;
    test_sort 'rand';
    # Tests can be at the package level
    use_ok( 'MyClass' );
    tests loner =&gt; sub {
        my $self = shift;
        ok( 1, "1 is the loneliest number... " );
    };
    tests not_ready =&gt; (
        todo =&gt; "Feature not implemented",
        code =&gt; sub { ... },
    );
    tests very_not_ready =&gt; (
        skip =&gt; "These tests will die if run"
        code =&gt; sub { ... },
    );
    run_tests();
    done_testing();</code></pre><h3>RSPEC WORKFLOW</h3><p>Here setup/teardown methods are declared in the order in which they are run, but they can really be declared anywhere within the describe block and the behavior will be identical.</p><pre><code>    describe example =&gt; sub {
        my $self = shift;
        my $number = 0;
        my $letter = 'A';
        before_all setup =&gt; sub { $number = 1 };
        before_each letter_up =&gt; sub { $letter++ };
        # it() is an alias for tests()
        it check =&gt; sub {
            my $self = shift;
            is( $letter, 'B', "Letter was incremented" );
            is( $number, 2,   "number was incremented" );
        };
        after_each reset =&gt; sub { $number = 1 };
        after_all teardown =&gt; sub {
            is( $number, 1, "number is back to 1" );
        };
        describe nested =&gt; sub {
            # This nested describe block will inherit before_each and
            # after_each from the parent block.
            ...
        };
        describe maybe_later =&gt; (
            todo =&gt; "We might get to this",
            code =&gt; { ... },
        );
    };
    describe addon =&gt; sub {
        my $self = shift;
        around_each localize_env =&gt; sub {
            my $self = shift;
            my ( $inner ) = @_;
            local %ENV = ( %ENV, foo =&gt; 'bar' );
            $inner-&gt;();
        };
        tests foo =&gt; sub {
            is( $ENV{foo}, 'bar', "in the localized environment" );
        };
    };</code></pre><h3>CASE WORKFLOW</h3><p>Cases are used when you have a test that you wish to run under several tests conditions. The following is a trivial example. Each test will be run once under each case. Beware! this will run (cases x tests), with many tests and cases this can be a huge set of actual tests. In this example 8 in total will be run.</p><p>Note: The 'cases' keyword is an alias to describe. case blocks can go into any workflow and will work as expected.</p><pre><code>    cases check_several_numbers =&gt; sub {
        my $number;
        case two   =&gt; sub { $number = 2 };
        case four  =&gt; sub { $number = 4 };
        case six   =&gt; sub { $number = 6 };
        case eight =&gt; sub { $number = 8 };
        tests is_even =&gt; sub {
            ok( !$number % 2, "number is even" );
        };
        tests only_digits =&gt; sub {
            like( $number, qr/^\d+$/i, "number is all digits" );
        };
    };</code></pre><h2>EXPORTS</h2>
<dl> 
<dt>with_tests( @CLASSES )</dt> 
<dd>Use tests defined in the specified classes.</dd> 
<dt>test_sort( sub { my @tests = @_; ...; return @tests })</dt> 
 
<dt>test_sort( 'sort' )</dt> 
 
<dt>test_sort( 'random' )</dt> 
 
<dt>test_sort( 'ordered' )</dt> 
<dd>Declare how tests should be sorted.</dd> 
<dt>cases( name =&gt; sub { ... })</dt> 
 
<dt>cases( 'name', %params, code =&gt; sub { ... })</dt> 
 
<dt>describe( name =&gt; sub { ... })</dt> 
 
<dt>describe( 'name', %params, code =&gt; sub { ... })</dt> 
<dd>Define a block that encapsulates workflow elements.</dd> 
<dt>tests( name =&gt; sub { ... })</dt> 
 
<dt>tests( 'name', %params, code =&gt; sub { ... })</dt> 
 
<dt>it( name =&gt; sub { ... })</dt> 
 
<dt>it( 'name', %params, code =&gt; sub { ... })</dt> 
<dd>Define a test block.</dd> 
<dt>case( name =&gt; sub { ... })</dt> 
 
<dt>case( 'name', %params, code =&gt; sub { ... })</dt> 
<dd>Define a case, each test will be run once per case that is defined at the same level (within the same describe or cases block).</dd> 
<dt>before_each( name =&gt; sub { ... })</dt> 
 
<dt>after_each( name =&gt; sub { ... })</dt> 
 
<dt>before_all( name =&gt; sub { ... })</dt> 
 
<dt>after_all( name =&gt; sub { ... })</dt> 
<dd>These define setup and teardown functions that will be run around tests.</dd> 
<dt>around_each( name =&gt; sub { ... })</dt> 
 
<dt>around_all( name =&gt; sub { ... })</dt> 
<dd>These are special additions to the setup and teardown methods. They are used like so:  <pre>    around_each localize_env =&gt; sub {
        my $self = shift;
        my ( $inner ) = @_;
        local %ENV = ( %ENV, foo =&gt; 'bar' );
        $inner-&gt;();
    };
    </pre> </dd> 
<dt><b>run_tests()</b></dt> 
<dd>This will finalize the meta-data (forbid addition of new tests) and run the tests.</dd>
</dl> <h2>AUTHORS</h2>
<p>Chad Granum exodist7@gmail.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013 Chad Granum</p>
<p>Test-Workflow is free software; Standard perl license.</p>
<p>Test-Workflow is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the license for more details.</p>
