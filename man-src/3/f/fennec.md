---
title: "Fennec(3)"
name: "fennec"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fennec/"
description: "Fennec – A testers toolbox, and best friend"
---

<p>Fennec – A testers toolbox, and best friend</p> <h2>DESCRIPTION</h2>
<p>Fennec ties together several testing related modules and enhances their functionality in ways you don't get loading them individually. Fennec makes testing easier, and more useful.</p> <h3>CAVEAT EMPTOR</h3>
<p>This module is deprecated in favor of Test2::Suite, specifically Test2::Tools::Spec and Test2::Bundle::SpecDeclare.</p> <h2>SYNOPSIS</h2>
<p>There are 2 ways to use Fennec. You can use Fennec directly, or you can use the shiny sugar-coated interface provided by the add-on module Fennec::Declare.</p><h3>VANILLA SYNTAX</h3><p>If Devel::Declare and its awesome power of syntax specification scares you, you can always write your Fennec tests in the stone age like this... just don't miss any semicolons.</p><p>t/some_test.t:</p><pre><code>    package TEST::SomeTest;
    use strict;
    use warnings;
    use Fennec(
        parallel  =&gt; 3,
        test_sort =&gt; 'random',
    );
    # This is optional, there is a default 'new' if you do not override it.
    sub new { ... }
    # Test blocks are called as methods on an instance of your test package.
    tests group_1 =&gt; sub {
        my $self = shift;
        ok( 1, "1 is true" );
    };
    test group_2 =&gt; (
        todo =&gt; 'This is not ready yet',
        code =&gt; sub {
            my $self = shift;
            ok( 0, "Not ready" );
        }
    );
    # It is important to always end a Fennec test with this function call.
    done_testing();</code></pre><h3>DECLARE SYNTAX</h3><p>Note: In order to use this you MUST install Fennec::Declare which is a separate distribution on cpan. This module is separate because it uses the controversial Devel::Declare module.</p><p>t/some_test.t:</p><pre><code>    package TEST::SomeTest;
    use strict;
    use warnings;
    use Fennec::Declare(
        parallel  =&gt; 3,
        test_sort =&gt; 'random',
    );
    # This is optional, there is a default 'new' if you do not override it.
    sub new { ... }
    # Test blocks are called as methods on an instance of your test package.
    tests group_1 {
        # Note: $self is automatically shifted for you.
        ok( $self, "Got self automatically" );
    };
    test group_2 ( todo =&gt; 'This is not ready yet' ) {
        # Note: $self is automatically shifted for you.
        ok( 0, "Not ready" );
    }
    # It is important to always end a Fennec test with this function call.
    done_testing;</code></pre><h2>FEATURES</h2> <h3>PROVIDED DIRECTLY BY FENNEC</h3>
<dl> 
<dt>Forking just works</dt> 
<dd>Forking in perl tests that use Test::Builder is perilous at best. Fennec initiates an Fennec::Collector class which sets up Test::Builder to funnel all test results to the main thread for rendering. A result of this is that forking just works.</dd> 
<dt>Concurrency, test blocks can run in parallel</dt> 
<dd>By default all &quot;test&quot; blocks are run in parallel with a cap of 3 concurrent processes. The process cap can be set with the &quot;parallel&quot; import argument.</dd> 
<dt>No need to maintain a test count</dt> 
<dd>The test count traditionally was used to ensure your file finished running instead of exiting silently too early. With Test::Builder and friends this has largely been replaced with the &quot;done_testing()&quot; function typically called at the end of tests. Fennec shares this concept, but takes it further, you MUST call &quot;done_testing()&quot; at the end of your test files. This is safer because it can be used to ensure your test script ran completely.</dd> 
<dt>Can be decoupled from Test::Builder</dt> 
<dd>Fennec is built with the assumption that Test::Builder and tools built from it will be used. However custom Fennec::Collector and Fennec::Runner classes can replace this assumption with any testing framework you want to use.</dd> 
<dt>Can run specific test blocks, excluding others</dt> 
<dd>Have you ever had a huge test that took a long time to run? Have you ever needed to debug a failing test at the end of the file? How many times did you need to sit through tests that didn't matter? <p>With Fennec you can specify the &quot;FENNEC_TEST&quot; environment variable with either a line number or test block name. Only tests defined on that line, or with that name will be run.</p> </dd> 
<dt>Predictability: Rand is always seeded with the date</dt> 
<dd>Randomizing the order in which test blocks are run can help find subtle interaction bugs. At the same time if tests are always in random order you cannot reliably reproduce a failure. <p>Fennec always seeds rand with the current date. This means that on any given date the test run order will always be the same. However different days test different orders. You can always specify the &quot;FENNEC_SEED&quot; environment variable to override the value used to seed rand.</p> </dd> 
<dt>Diag output is coupled with test output</dt> 
<dd>When you run a Fennec test with a verbose harness (prove -v) the diagnostic output will be coupled with the TAP output. This is done by sending both output to STDOUT. In a non-verbose harness the diagnostics will be sent to STDERR per usual.</dd> 
<dt>Works with Moose</dt> 
<dd>All your test classes are instantiated objects. You can use Moose to define these test classes. But you do not have to, you are not forced to use OOP in your tests.</dd>
</dl> <h3>PROVIDED BY MODULES LOADED BY FENNEC</h3>
<dl> 
<dt>The 3 most common and useful Test::* modules</dt> 
<dd>Test::More, Test::Warn, Test::Exception</dd> 
<dt>RSPEC support</dt> 
<dd>Those familiar with Ruby may already know about the RSPEC testing process. In general you &quot;describe&quot; something that is to be tested, then you define setup and teardown methods (&quot;before_all&quot;, &quot;before_each&quot;, &quot;after_all&quot;, &quot;after_each&quot;) and then finally you test &quot;it&quot;. See the &quot;EXAMPLES&quot; section or Test::Workflow for more details.</dd> 
<dt>Test re-ordering, tests can run in random, sorted, or defined order.</dt> 
<dd>When you load Fennec you can specify a test order. The default is random. You can also use the order in which they are defined, or sorted (alphabetically) order. If necessary you can pass in a sorting function that takes a list of all test-objects as arguments. <p><i>Provided by Test::Workflow</i></p> </dd> 
<dt>Reusable test modules</dt> 
<dd>You can write tests in modules using Test::Workflow and then import those tests into Fennec tests. This is useful if you have tests that you want run in several, or even all test files. <p><i>Provided by Test::Workflow</i></p> </dd> 
<dt>Incredibly powerful mocking with a simple API</dt> 
<dd>You can create classless object instances from a specification on the fly, define new packages, or override existing packages. <p><i>Provided by Mock::Quick</i></p> </dd>
</dl> <h2>DEFAULT IMPORTED MODULES</h2>
<p><b>Note:</b> These can be overridden either on import, or by subclassing Fennec.</p>
<dl> 
<dt>Child - Forking for dummies</dt> 
<dd>Child is an OO interface to forking that removes all the boilderplate such as checking if the pid changed, and making sure you exit the child process.</dd> 
<dt>Mock::Quick - Mocking without the eye gouging</dt> 
<dd>Mock::Quick is a mocking library that makes mocking easy. In addition it uses a declarative style interface. Unlike most other mocking libraries on CPAN, it does not make people want to gouge their eyes out and curl up in the fetal position.</dd> 
<dt>Test::Workflow - RSPEC for perl.</dt> 
<dd>Test::Workflow is a testing library written specifically for Fennec. This library provides RSPEC workflow functions and structure. It can be useful on its own, but combined with Fennec it gets concurrency.</dd> 
<dt>Test::More</dt> 
<dd>Tried and True testing module that everyone uses.</dd> 
<dt>Test::Warn</dt> 
<dd>Test::Warn - Test code that issues warnings.</dd> 
<dt>Test::Exception</dt> 
<dd>Test::Exception - Test code that throws exceptions</dd>
</dl> <h2>IMPORT ARGUMENTS</h2>
<dl> 
<dt>base =&gt; 'Some::Base'</dt> 
<dd>Load the specified module and make it the base class for your test class.</dd> 
<dt>class =&gt; 'What::To::Test'</dt> 
<dd>Used to specify the name of the package your test file is validating. When this parameter is specified 3 things are done for you: The class is automatically loaded, the $CLASS variable is imported and contains the module name, and the <b>class()</b> subroutine is defined and returns the name.  <pre>    use Fennec class =&gt; 'Foo::Bar';
    ok( $INC{'Foo/Bar.pm'}, &quot;Loaded 'Foo::Bar'&quot; );
    is( $CLASS, 'Foo::Bar', &quot;We have \$CLASS&quot; );
    is( class(), 'Foo::Bar', &quot;We have class()&quot; );
    tests method =&gt; sub {
        my $self = shift;
        is( $self-&gt;class(), 'Foo::Bar', &quot;We have class() method&quot; );
    };
    done_testing;
    </pre> </dd> 
<dt>parallel =&gt; $PROC_LIMIT</dt> 
<dd>How many test blocks can be run in parallel. Default is 3. Set to 1 to fork for each test, but only run one at a time. Set to 0 to prevent forking. <p>You can also set this using the $FENNEC_PARALLEL environment variable.</p> </dd> 
<dt>debug =&gt; 1</dt> 
<dd>Enable tracking debugging information. At the end of the Fennec run it will present you with a CSV temp file. This file lists all blocks that are run, and mocks that are made in sequence from top to bottom. The actions are split into columns by PID. This is usedul when debugging potential race-conditions when using parallel testing. <p>Example:</p>  <pre>    26150,26151,26152,26153,26154
    0 26150 BLOCK 54-&gt;78 child: outer_wrap, , , , , 
     ,1 26151 BLOCK 47-&gt;52 test: class_store, , , , 
    0 26150 MOCK Foo =&gt; (outer), , , , , 
    0 26150 BLOCK 58-&gt;61 before_all: ba, , , , , 
     , ,2 26152 MOCK Foo =&gt; (outer), , , 
     , ,2 26152 BLOCK 63-&gt;66 before_each: be, , , 
     , ,2 26152 BLOCK 68-&gt;72 test: the_check, , , 
     , , ,3 26153 BLOCK 16-&gt;31 test: object, , 
     , , , ,4 26154 BLOCK 33-&gt;45 test: class,
    </pre> <p>You can use this in a spreadsheet program, or use this command to look at it in a more friendly way.</p>  <pre>    column -s, -t &lt; '/path/to/tempfile' | less -#2 -S
    </pre> </dd> 
<dt>collector_class =&gt; 'Fennec::Collector::TB::TempFiles'</dt> 
<dd>Specify which collector to use. Defaults to a Test::Builder based collector that uses temp files to funnel tests from child procs to the parent. <p>You generally won't need to specify this, unless you use a test infrastructure that is neither TAP nore Test::Builder based.</p> </dd> 
<dt>runner_class =&gt; 'Fennec::Runner'</dt> 
<dd>Specify the runner class. You probably don't need this.</dd> 
<dt>runner_params =&gt; { ... }</dt> 
<dd>Lets you specify arguments used when Fennec::Runner is initialized.</dd> 
<dt>skip_without =&gt; [ 'Need::This', 'And::This' ]</dt> 
<dd>Tell Fennec to skip the test file if any of the specified modules are missing.</dd> 
<dt>test_sort =&gt; $SORT</dt> 
<dd>Options: 'random', 'sorted', 'ordered', or a code block. <p>Code block accepts a list of Test::Workflow::Test objects.</p> </dd> 
<dt>utils =&gt; [ 'Test::Foo', ... ]</dt> 
<dd>Load these modules instead of the default list. <p>If you need to specify import arguments for any specific util class, you can use the class name as the key with an arrayref containing the arguments.</p>  <pre>    use Fennec(
        utils          =&gt; [ 'Some::Module' ],
        'Some::Module' =&gt; [ arg =&gt; $val, ... ],
    );
    </pre> </dd> 
<dt>with_tests =&gt; [ 'Reusable::Tests', 'Common::Tests' ]</dt> 
<dd>Load these modules that have reusable tests. Reusable tests are tests that are common to multiple test files.</dd> 
<dt>seed =&gt; '...'</dt> 
<dd>Set the random seed to be used. Defaults to current date, can be overridden by the FENNEC_SEED environment variable.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>FENNEC_SEED</dt> 
<dd>Can be used to set a specific random seed</dd> 
<dt>FENNEC_TEST</dt> 
<dd>Can be used to tell Fennec to only run specific tests (can be given a line number or a block name).</dd> 
<dt>FENNEC_DEBUG</dt> 
<dd>When true internal debugging is turned on.</dd>
</dl> <h2>EXPORTED FUNCTIONS</h2> <h3>FROM FENNEC</h3>
<dl> 
<dt><b>done_testing()</b></dt> 
 
<dt>done_testing(sub { ... })</dt> 
<dd>Should be called at the end of your test file to kick off the RSPEC tests. Always returns 1, so you can use it as the last statement of your module. You must only ever call this once per test file. <p><b>Never</b> put tests below the done_testing call. If you want tests to run AFTER the RSPEC workflow completes, you can pass done_testing a coderef with the tests.</p>  <pre>    done_testing( sub {
        ok( 1, &quot;This runs after the RSPEC workflow&quot; );
    });
    </pre> </dd>
</dl> <h3>FROM Test::Workflow</h3>
<p>See Test::Workflow or &quot;EXAMPLES&quot; for more details.</p>
<dl> 
<dt>with_tests 'Module::Name';</dt> 
<dd>Import tests from a module</dd> 
<dt>tests $name =&gt; sub { ... };</dt> 
 
<dt>tests $name =&gt; ( %params );</dt> 
 
<dt>it $name =&gt; sub { ... };</dt> 
 
<dt>it $name =&gt; ( %params );</dt> 
<dd>Define a test block</dd> 
<dt>describe $name =&gt; sub { ... };</dt> 
<dd>Describe a set of tests (group tests and setup/teardown functions)</dd> 
<dt>case $name =&gt; sub { ... };</dt> 
<dd>Used to run a set of tests against multiple conditions</dd> 
<dt>before_all $name =&gt; sub { ... };</dt> 
<dd>Setup, run once before any tests in the describe scope run.</dd> 
<dt>before_case $name =&gt; sub { ... };</dt> 
<dd>Setup, run before any case blocks are run.</dd> 
<dt>before_each $name =&gt; sub { ... };</dt> 
 
<dt>after_case $name =&gt; sub { ... };</dt> 
<dd>Setup, run once per test, just before it runs. Both run after the case block (if there is one).</dd> 
<dt>around_each $name =&gt; sub { ... };</dt> 
<dd>Setup and/or teardown.</dd> 
<dt>after_each $name =&gt; sub { ... };</dt> 
<dd>Teardown, run once per test, after it finishes.</dd> 
<dt>after_all $name =&gt; sub { ... };</dt> 
<dd>Teardown, run once, after all tests in the describe scope complete.</dd>
</dl> <h3>FROM Mock::Quick</h3>
<p>See Mock::Quick or &quot;EXAMPLES&quot; for more details.</p>
<dl> 
<dt>my $control = qclass $CLASS =&gt; ( %PARAMS, %OVERRIDES );</dt> 
 
<dt>my $control = qtakeover $CLASS =&gt; ( %PARAMS, %OVERRIDES );</dt> 
 
<dt>my $control = qimplement $CLASS =&gt; ( %PARAMS, %OVERRIDES );</dt> 
 
<dt>my $control = qcontrol $CLASS =&gt; ( %PARAMS, %OVERRIDES );</dt> 
<dd>Used to define, takeover, or override parts of other packages.</dd> 
<dt>my $obj = qobj( %PARAMS );</dt> 
 
<dt>my ( $obj, $control ) = qobjc( %PARAMS );</dt> 
 
<dt>my $obj = qstrict( %PARAMS );</dt> 
 
<dt>my ( $obj, $control ) = qstrictc( %PARAMS );</dt> 
<dd>Define an object specification, quickly.</dd> 
<dt>my $clear = <b>qclear()</b>;</dt> 
<dd>Used to clear a field in a quick object.</dd> 
<dt>my $meth = qmeth { ... };</dt> 
 
<dt>my $meth = qmeth( sub { ... } );</dt> 
<dd>Used to define a method for a quick object.</dd>
</dl> <h3>OTHER</h3>
<p>See Test::More, Test::Warn, and Test::Exception</p> <h2>EXAMPLES</h2>
<p>Examples can be the best form of documentation.</p> <h3>SIMPLE</h3>
<p><i>VANILLA SYNTAX</i></p>
<p>t/simple.t</p>

<pre>    use strict;
    use warnings;
    use Fennec;
    use_ok 'Data::Dumper';
    tests dumper =&gt; sub {
        my $VAR1;
        is_deeply(
            eval Dumper({ a =&gt; 1 }),
            { a =&gt; 1 },
            &quot;Serialize and De-Serialize&quot;
        );
    };
    tests future =&gt; (
        todo =&gt; &quot;Not ready yet&quot;,
        code =&gt; sub {
            ok( 0, &quot;I still have to write these&quot; );
        },
    );
    done_testing;
</pre>
<p><i>DECLARE SYNTAX</i></p>
<p>t/simple.t</p>

<pre>    use strict;
    use warnings;
    use Fennec::Declare;
    use_ok 'Data::Dumper';
    tests dumper {
        my $VAR1;
        is_deeply(
            eval Dumper({ a =&gt; 1 }),
            { a =&gt; 1 },
            &quot;Serialize and De-Serialize&quot;
        );
        is(
            eval { no strict; Dumper( { a =&gt; 1 } ) },
            { a =&gt; 1 },
            &quot;Serialize and De-Serialize&quot;
        );
    }
    tests future( todo =&gt; &quot;Not ready yet&quot; ) {
        ok( 0, &quot;I still have to write these&quot; );
    }
    done_testing;
</pre> <h3>RUN TESTS UNDER DIFFERENT CONDITIONS</h3>
<p>This example shows 4 conditions ($letter as 'a', 'b', 'c', and 'd'). It also has 2 test blocks, one that verifies $letter is a letter, the other verifies it is lowercase. Each test block will be run once for each condition, 2*4=8, so in total 8 tests will be run.</p>
<p><i>VANILLA</i></p>
<p>sample.t:</p>

<pre>    use strict;
    use warnings;
    use Fennec;
    my $letter;
    case a =&gt; sub { $letter = 'a' };
    case b =&gt; sub { $letter = 'b' };
    case c =&gt; sub { $letter = 'c' };
    case d =&gt; sub { $letter = 'd' };
    tests is_letter =&gt; sub {
        like( $letter, qr/^[a-z]$/i, &quot;Got a letter&quot; );
    };
    tests is_lowercase =&gt; sub {
        is( $letter, lc( $letter ), &quot;Letter is lowercase&quot; );
    };
    done_testing;
</pre>
<p><i>OBJECT ORIENTED</i></p>
<p>sample.t</p>

<pre>    use strict;
    use warnings;
    use Fennec;
    sub letter {
        my $self = shift;
        ( $self-&gt;{letter} ) = @_ if @_;
        return $self-&gt;{letter};
    }
    describe letters =&gt; sub {
        case a =&gt; sub { shift-&gt;letter('a') };
        case b =&gt; sub { shift-&gt;letter('b') };
        case c =&gt; sub { shift-&gt;letter('c') };
        case d =&gt; sub { shift-&gt;letter('d') };
        tests is_letter =&gt; sub {
            my $self = shift;
            like( $self-&gt;letter, qr/^[a-z]$/i, &quot;Got a letter&quot; );
        };
        tests is_lowercase =&gt; sub {
            my $self = shift;
            is( $self-&gt;letter, lc( $self-&gt;letter ), &quot;Letter is lowercase&quot; );
        };
    };
    done_testing;
</pre>
<p><i>DECLARE</i></p>
<p><b>Note:</b> no need to shift $self, it is done for you!</p>
<p>sample.t</p>

<pre>    use strict;
    use warnings;
    use Fennec::Declare;
    sub letter {
        my $self = shift;
        ( $self-&gt;{letter} ) = @_ if @_;
        return $self-&gt;{letter};
    }
    describe letters {
        case a { $self-&gt;letter('a') }
        case b { $self-&gt;letter('b') }
        case c { $self-&gt;letter('c') }
        case d { $self-&gt;letter('d') }
        tests is_letter {
            like( $self-&gt;letter, qr/^[a-z]$/i, &quot;Got a letter&quot; );
        }
        tests is_lowercase {
            is( $self-&gt;letter, lc( $self-&gt;letter ), &quot;Letter is lowercase&quot; );
        }
    }
    done_testing;
</pre> <h3>MOCKING</h3>
<p>See Mock::Quick for more details</p>
<p><i>OBJECT ON THE FLY</i></p>

<pre>    my $obj = qobj(
        foo =&gt; 'foo',
        bar =&gt; qmeth { 'bar' },
        baz =&gt; sub { 'baz' },
    );
    is( $obj-&gt;foo, 'foo' );
    is( $obj-&gt;bar, 'bar' );
    is( ref $obj-&gt;baz, 'CODE', &quot;baz is a method that returns a coderef&quot; );
    # All methods autovivify as read/write accessors:
    lives_ok { $obj-&gt;blah( 'x' ) };
    # use qstrict() to make an object that does not autovivify accessors.
</pre>
<p><i>SCOPE OF MOCKS IN FENNEC</i></p>
<p>With vanilla Mock::Quick a mock is destroyed when the control object is destroyed.</p>

<pre>    my $control = qtakeover Foo =&gt; (blah =&gt; 'blah');
    is( Foo-&gt;blah, 'blah', &quot;got mock&quot; );
    $control = undef;
    ok( !Foo-&gt;can('blah'), &quot;Mock destroyed&quot; );
    # WITHOUT FENNEC This issues a warning, the $control object is ignored so
    # the mock is destroyed before it can be used.
    qtakover Foo =&gt; (blah =&gt; 'blah');
    ok( !Foo-&gt;can('blah'), &quot;Mock destroyed before it could be used&quot; );
</pre>
<p>With the workflow support provided by Fennec, you can omit the control object and let the mock be scoped implicitly.</p>

<pre>    tests implicit_mock_scope =&gt; sub {
        my $self = shift;
        can_ok( $self, 'QINTERCEPT' );
        qtakeover Foo =&gt; (blah =&gt; sub { 'blah' });
        is( Foo-&gt;blah, 'blah', &quot;Mock not auto-destroyed&quot; );
    };
    describe detailed_implicit_mock_scope =&gt; sub {
        qtakeover Foo =&gt; ( outer =&gt; 'outer' );
        ok( !Foo-&gt;can( 'outer' ), &quot;No Leak&quot; );
        before_all ba =&gt; sub {
            qtakeover Foo =&gt; ( ba =&gt; 'ba' );
            can_ok( 'Foo', qw/outer ba/ );
        };
        before_each be =&gt; sub {
            qtakeover Foo =&gt; ( be =&gt; 'be' );
            can_ok( 'Foo', qw/outer ba be/ );
        };
        tests the_check =&gt; sub {
            qtakeover Foo =&gt; ( inner =&gt; 'inner' );
            can_ok( 'Foo', qw/outer ba be inner/ );
        };
        ok( !Foo-&gt;can( 'outer' ), &quot;No Leak&quot; );
        ok( !Foo-&gt;can( 'ba' ), &quot;No Leak&quot; );
        ok( !Foo-&gt;can( 'be' ), &quot;No Leak&quot; );
        ok( !Foo-&gt;can( 'inner' ), &quot;No Leak&quot; );
    };
</pre>
<p><i>TAKEOVER AN EXISTING CLASS</i></p>

<pre>    require Some::Class;
    my $control = qtakeover 'Some::Class' =&gt; (
        # Override some methods:
        foo =&gt; sub { 'foo' },
        bar =&gt; sub { 'bar' },
        # For methods that return a simple value you don't actually need to
        # wrap them in a sub.
        baz =&gt; 'bat',
    );
    is( Some::Class-&gt;foo, 'foo' );
    is( Some::Class-&gt;bar, 'bar' );
    # Use the control object to make another override
    $control-&gt;override( foo =&gt; 'FOO' );
    is( Some::Class-&gt;foo, 'FOO' );
    # Original class is restored when $control falls out of scope.
    $control = undef;
</pre>
<p><i>MOCK A CLASS INSTEAD OF LOADING THE REAL ONE</i></p>
<p>This will prevent the real class from loading if code tries to &quot;require&quot; or &quot;use&quot; it. However when the control object falls out of scope you will be able to load the real one again.</p>

<pre>    my $control = qimplement 'Some::Class' =&gt; (
        my_method =&gt; sub { ... }
        simple    =&gt; 'foo',
    );
</pre>
<p><i>MOCK AN ANONYMOUS CLASS</i></p>

<pre>    my $control = qclass(
        -with_new =&gt; 1, # Make a constructor for us
        method =&gt; sub { ... },
        simple =&gt; 'foo',
    );
    my $obj = $control-&gt;package-&gt;new;
</pre> <h3>REUSABLE TEST LIBRARIES</h3>
<p>This is a test library that verifies your test file uses strict in the first 3 lines. You can also pass &quot;with_tests =&gt; [ 'Some::Test::Lib' ]&quot; as an import argument to Fennec. This matters because you can subclass Fennec to always include this library.</p>
<p>t/test.t</p>

<pre>    use strict;
    use warnings;
    use Fennec;
    with_tests 'Some::Test::Lib';
    done_testing;
</pre>
<p>lib/Some/Test/Lib.pm</p>

<pre>    package Some::Test::Lib;
    use Test::Workflow;
    use Test::More;
    use Scalar::Util qw/blessed/;
    tests check_use_strict =&gt; sub {
        my $self  = shift;
        my $class = blessed $self;
        my $file = $class;
        $file =~ s{::}{/}g;
        $file .= '.pm';
        my $full = $INC{$file};
        ok( -e $full, &quot;Found path and filename for $class&quot; );
        open( my $fh, '&lt;', $full ) || die $!;
        my $found = 0;
        for ( 1 .. 3 ) {
            $found = &lt;$fh&gt; =~ m/^\s*use strict;\s*$/;
            last if $found;
        }
        close($fh);
        ok( $found, &quot;'use strict;' is in the first 3 lines of the test file&quot; );
    }
    1;
</pre> <h3>POST TESTS</h3>
<p>You cannot put any tests under &quot;done_testing()&quot; Doing so will cause problems. However you can put tests IN done_testing.</p>

<pre>    use strict;
    use warnings;
    use Fennec;
    my $foo = 1;
    is( $foo, 1, &quot;foo is 1&quot; );
    done_testing(
        sub {
            is( $foo, 1, &quot;foo is still 1&quot; );
        }
    );
</pre> <h3>RSPEC</h3>
<p>The following test will produce output similar to the following. Keep in mind that the concurrent nature of Fennec means that the lines for each process may appear out of order relative to lines from other processes. Lines for any given process will always be in the correct order though.</p>
<p>Spacing has been added, and process output has been grouped together, except for the main process to demonstrate that after_all really does come last.</p>

<pre>    # PID          OUTPUT
    #---------------------------------------------
    7253 describe runs long before everything else
    7253 before_all runs first
    7254 case runs between before_all and before_each
    7254 before_each runs just before tests
    7254 tests run in the middle
    7254 after_each runs just after tests
    7255 before_each runs just before tests
    7255 This test inherits the before and after blocks from the parent describe.
    7255 after_each runs just after tests
    7253 after_all runs last.
</pre>
<p>sample.t</p>

<pre>    use strict;
    use warnings;
    use Fennec;
    describe order =&gt; sub {
        print &quot;$$ describe runs long before everything else\n&quot;;
        before_all setup_a =&gt; sub {
            print &quot;$$ before_all runs first\n&quot;;
        };
        case a_case =&gt; sub {
            print &quot;$$ case runs between before_all and before_each\n&quot;;
        };
        before_each setup_b =&gt; sub {
            print &quot;$$ before_each runs just before tests\n&quot;;
        };
        tests a_test =&gt; sub {
            print &quot;$$ tests run in the middle\n&quot;;
        };
        after_each teardown_b =&gt; sub {
            print &quot;$$ after_each runs just after tests\n&quot;;
        };
        after_all teardown_a =&gt; sub {
            print &quot;$$ after_all runs last.\n&quot;;
        };
        describe nested =&gt; sub {
            tests b_test =&gt; sub {
                print &quot;$$ This test inherits the before/after/case blocks from the parent describe.\n&quot;;
            };
        };
    };
    done_testing;
</pre> <h2>MANUAL</h2>
<p>The manual can be found here: Fennec::Manual it is a sort of Nexus for documentation, including this document.</p> <h2>VIM INTEGRATION</h2>
<p>Insert this into your .vimrc file to bind the F8 key to running the test block directly under your cursor. You can be on any line of the test block (except in some cases the first or last line.</p>

<pre>    function! RunFennecLine()
        let cur_line = line(&quot;.&quot;)
        exe &quot;!FENNEC_TEST='&quot; . cur_line . &quot;' prove -v -I lib %&quot;
    endfunction
    &quot; Go to command mode, save the file, run the current test
    :map &lt;F8&gt; &lt;ESC&gt;:w&lt;cr&gt;:call RunFennecLine()&lt;cr&gt;
    :imap &lt;F8&gt; &lt;ESC&gt;:w&lt;cr&gt;:call RunFennecLine()&lt;cr&gt;
</pre> <h2>RUNNING FENNEC TEST FILES IN PARALLEL</h2>
<p>The best option is to use prove with the -j flag.</p>
<p><b>Note: The following is no longer a recommended practice, it is however still</b> <b>supported</b></p>
<p>You can also create a custom runner using a single .t file to run all your Fennec tests. This has caveats though, such as not knowing which test file had problems without checking the failure messages.</p>
<p>This will find all *.ft and/or *.pm modules under the t/ directory. It will load and run any found. These will be run in parallel</p>
<p>t/runner.t <br/> #!/usr/bin/perl <br/> use strict; <br/> use warnings;</p>

<pre>    # Paths are optional, if none are specified it defaults to 't/'
    use Fennec::Finder( 't/' );
    # The next lines are optional, if you have no custom configuration to apply
    # you can jump right to 'done_testing'.
    # Get the runner (singleton)
    my $runner = Fennec::Finder-&gt;new;
    $runner-&gt;parallel( 3 );
    # You must call this.
    run();
</pre> <h2>AUTHORS</h2>
<p>Chad Granum exodist7@gmail.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013 Chad Granum</p>
<p>Fennec is free software; Standard perl license (GPL and Artistic).</p>
<p>Fennec is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the license for more details.</p>
