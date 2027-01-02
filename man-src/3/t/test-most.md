---
title: "Test::Most(3)"
name: "test-most"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-most/"
description: "Test::Most – Most commonly needed test functions and features."
---

<p>Test::Most – Most commonly needed test functions and features.</p> <h2>VERSION</h2>
<p>Version 0.41</p> <h2>SYNOPSIS</h2>
<p>Instead of this:</p><pre><code>    use strict;
    use warnings;
    use Test::Exception 0.88;
    use Test::Differences 0.500;
    use Test::Deep 0.106;
    use Test::Warn 0.11;
    use Test::More tests =&gt; 42;</code></pre><p>You type this:</p><pre><code>    use Test::Most tests =&gt; 42;</code></pre><h2>DESCRIPTION</h2>
<p>Test::Most exists to reduce boilerplate and to make your testing life easier. We provide &quot;one stop shopping&quot; for most commonly used testing modules. In fact, we often require the latest versions so that you get bug fixes through Test::Most and don't have to keep upgrading these modules separately.</p>
<p>This module provides you with the most commonly used testing functions, along with automatically turning on strict and warning and gives you a bit more fine-grained control over your test suite.</p>

<pre>    use Test::Most tests =&gt; 4, 'die';
    ok 1, 'Normal calls to ok() should succeed';
    is 2, 2, '... as should all passing tests';
    eq_or_diff [3], [4], '... but failing tests should die';
    ok 4, '... will never get to here';
</pre>
<p>As you can see, the &quot;eq_or_diff&quot; test will fail. Because 'die' is in the import list, the test program will halt at that point.</p>
<p>If you do not want strict and warnings enabled, you must explicitly disable them. Thus, you must be explicit about what you want and no longer need to worry about accidentally forgetting them.</p>

<pre>    use Test::Most tests =&gt; 4;
    no strict;
    no warnings;
</pre> <h2>EXPORT</h2>
<p>All functions from the following modules will automatically be exported into your namespace:</p>
<ul> <li>Test::More</li> <li>Test::Exception</li> <li>Test::Differences</li> <li>Test::Deep</li> <li>Test::Warn</li>
</ul>
<p>Functions which are <i>optionally</i> exported from any of those modules must be referred to by their fully-qualified name:</p>

<pre>  Test::Deep::render_stack( $var, $stack );
</pre> <h2>FUNCTIONS</h2>
<p>Several other functions are also automatically exported:</p> <h3>&quot;die_on_fail&quot;</h3>
<pre> die_on_fail;
 is_deeply $foo, bar, '... we throw an exception if this fails';
</pre>
<p>This function, if called, will cause the test program to throw a Test::Most::Exception, effectively halting the test.</p> <h3>&quot;bail_on_fail&quot;</h3>
<pre> bail_on_fail;
 is_deeply $foo, bar, '... we bail out if this fails';
</pre>
<p>This function, if called, will cause the test suite to <b>BAIL_OUT()</b> if any tests fail after it.</p> <h3>&quot;restore_fail&quot;</h3>
<pre> die_on_fail;
 is_deeply $foo, bar, '... we throw an exception if this fails';
 restore_fail;
 cmp_bag(\@got, \@bag, '... we will not throw an exception if this fails';
</pre>
<p>This restores the original test failure behavior, so subsequent tests will no longer throw an exception or <b>BAIL_OUT()</b>.</p> <h3>&quot;set_failure_handler&quot;</h3>
<p>If you prefer other behavior to 'die_on_fail' or 'bail_on_fail', you can set your own failure handler:</p>

<pre> set_failure_handler( sub {
     my $builder = shift;
     if ( $builder &amp;&amp; $builder-&gt;{Test_Results}[-1] =~ /critical/ ) {
        send_admin_email(&quot;critical failure in tests&quot;);
     }
 } );
</pre>
<p>It receives the &quot;Test::Builder&quot; instance as its only argument.</p>
<p><b>Important</b>: Note that if the failing test is the very last test run, then the $builder will likely be undefined. This is an unfortunate side effect of how &quot;Test::Builder&quot; has been designed.</p> <h3>&quot;explain&quot;</h3>
<p>Similar to note(), the output will only be seen by the user by using the &quot;-v&quot; switch with &quot;prove&quot; or reading the raw TAP.</p>
<p>Unlike note(), any reference in the argument list is automatically expanded using &quot;Data::Dumper&quot;. Thus, instead of this:</p>

<pre> my $self = Some::Object-&gt;new($id);
 use Data::Dumper;
 explain 'I was just created', Dumper($self);
</pre>
<p>You can now just do this:</p>

<pre> my $self = Some::Object-&gt;new($id);
 explain 'I was just created:  ', $self;
</pre>
<p>That output will look similar to:</p>

<pre> I was just created: bless( {
   'id' =&gt; 2,
   'stack' =&gt; []
 }, 'Some::Object' )
</pre>
<p>Note that the &quot;dumpered&quot; output has the &quot;Data::Dumper&quot; variables $Indent, &quot;Sortkeys&quot; and &quot;Terse&quot; all set to the value of 1 (one). This allows for a much cleaner diagnostic output and at the present time cannot be overridden.</p>
<p>Note that Test::More's &quot;explain&quot; acts differently. This &quot;explain&quot; is equivalent to &quot;note explain&quot; in Test::More.</p> <h3>&quot;show&quot;</h3>
<p>Experimental. Just like &quot;explain&quot;, but also tries to show you the lexical variable names:</p>

<pre> my $var   = 3;
 my @array = qw/ foo bar /;
 show $var, \@array;
 __END__
 $var = 3;
 @array = [
     'foo',
     'bar'
 ];
</pre>
<p>It will show $VAR1, $VAR2 ... $VAR_N for every variable it cannot figure out the variable name to:</p>

<pre> my @array = qw/ foo bar /;
 show @array;
 __END__
 $VAR1 = 'foo';
 $VAR2 = 'bar';
</pre>
<p>Note that this relies on Data::Dumper::Names version 0.03 or greater. If this is not present, it will warn and call explain instead. Also, it can only show the names for lexical variables. Globals such as %ENV or &quot;%@&quot; are not accessed via PadWalker and thus cannot be shown. It would be nice to find a workaround for this.</p> <h3>&quot;always_explain&quot; and &quot;always_show&quot;</h3>
<p>These are identical to &quot;explain&quot; and &quot;show&quot;, but like Test::More's &quot;diag&quot; function, these will always emit output, regardless of whether or not you're in verbose mode.</p> <h3>&quot;all_done&quot;</h3>
<p><b>DEPRECATED</b>. Use the new done_testing() (added in Test::More since 0.87_01). Instead. We're leaving this in here for a long deprecation cycle. After a while, we might even start warning.</p>
<p>If the plan is specified as &quot;defer_plan&quot;, you may call &amp;all_done at the end of the test with an optional test number. This lets you set the plan without knowing the plan before you run the tests.</p>
<p>If you call it without a test number, the tests will still fail if you don't get to the end of the test. This is useful if you don't want to specify a plan but the tests exit unexpectedly. For example, the following would <i>pass</i> with &quot;no_plan&quot; but fails with &quot;all_done&quot;.</p>

<pre> use Test::More 'defer_plan';
 ok 1;
 exit;
 ok 2;
 all_done;
</pre>
<p>See &quot;Deferred plans&quot; for more information.</p> <h2>EXPORT ON DEMAND</h2>
<p>The following will be exported only if requested:</p> <h3>&quot;timeit&quot;</h3>
<p>Prototype: timeit(&amp;;$)</p>
<p>This function will warn if &quot;Time::HiRes&quot; is not installed. The test will still be run, but no timing information will be displayed.</p>

<pre> use Test::Most 'timeit';
 timeit { is expensive_function(), $some_value, $message }
    &quot;expensive_function()&quot;;
 timeit { is expensive_function(), $some_value, $message };
</pre>
<p>&quot;timeit&quot; accepts a code reference and an optional message. After the test is run, will &quot;explain&quot; the time of the function using &quot;Time::HiRes&quot;. If a message is supplied, it will be formatted as:</p>

<pre>  sprintf &quot;$message: took %s seconds&quot; =&gt; $time;
</pre>
<p>Otherwise, it will be formatted as:</p>

<pre>  sprintf &quot;$filename line $line: took %s seconds&quot; =&gt; $time;
</pre> <h2>DIE OR BAIL ON FAIL</h2>
<p>Sometimes you want your test suite to throw an exception or <b>BAIL_OUT()</b> if a test fails. In order to provide maximum flexibility, there are three ways to accomplish each of these.</p> <h3>Import list</h3>
<pre> use Test::Most 'die', tests =&gt; 7;
 use Test::Most qw&lt; no_plan bail &gt;;
</pre>
<p>If &quot;die&quot; or &quot;bail&quot; is anywhere in the import list, the test program/suite will throw a &quot;Test::Most::Exception&quot; or BAIL_OUT() as appropriate the first time a test fails. Calling &quot;restore_fail&quot; anywhere in the test program will restore the original behavior (not throwing an exception or bailing out).</p> <h3>Functions</h3>
<pre> use Test::Most 'no_plan';
 ok $bar, 'The test suite will continue if this passes';
 die_on_fail;
 is_deeply $foo, bar, '... we throw an exception if this fails';
 restore_fail;
 ok $baz, 'The test suite will continue if this passes';
</pre>
<p>The &quot;die_on_fail&quot; and &quot;bail_on_fail&quot; functions will automatically set the desired behavior at runtime.</p> <h3>Environment variables</h3>
<pre> DIE_ON_FAIL=1 prove t/
 BAIL_ON_FAIL=1 prove t/
</pre>
<p>If the &quot;DIE_ON_FAIL&quot; or &quot;BAIL_ON_FAIL&quot; environment variables are true, any tests which use &quot;Test::Most&quot; will throw an exception or call BAIL_OUT on test failure.</p> <h2>MISCELLANEOUS</h2> <h3>Moose</h3>
<p>It used to be that this module would produce a warning when used with Moose:</p>

<pre>    Prototype mismatch: sub main::blessed ($) vs none
</pre>
<p>This was because Test::Deep exported a blessed() function by default, but its prototype did not match the Moose version's prototype. We now exclude the Test::Deep version by default. If you need it, you can call the fully-qualified version or request it on the command line:</p>

<pre>    use Test::Most 'blessed';
</pre>
<p>Note that as of version 0.34, &quot;reftype&quot; is also excluded from &quot;Test::Deep&quot;'s import list. This was causing issues with people trying to use &quot;Scalar::Util&quot;'s &quot;reftype&quot; function.</p> <h3>Excluding Test Modules</h3>
<p>Sometimes you want a exclude a particular test module. For example, Test::Deep, when used with Moose, produces the following warning:</p>

<pre>    Prototype mismatch: sub main::blessed ($) vs none
</pre>
<p>You can exclude this with by adding the module to the import list with a '-' symbol in front:</p>

<pre>    use Test::Most tests =&gt; 42, '-Test::Deep';
</pre>
<p>See &lt;https://rt.cpan.org/Ticket/Display.html?id=54362&amp;results=e73ff63c5bf9ba0f796efdba5773cf3f&gt; for more information.</p> <h3>Excluding Test Symbols</h3>
<p>Sometimes you don't want to exclude an entire test module, but just a particular symbol that is causing issues You can exclude the symbol(s) in the standard way, by specifying the symbol in the import list with a '!' in front:</p>

<pre>    use Test::Most tests =&gt; 42, '!throws_ok';
</pre> <h3>Deferred plans</h3>
<p><b>DEPRECATED</b> and will be removed in some future release of this module. Using &quot;defer_plan&quot; will carp(). Use done_testing() from Test::More instead.</p>

<pre> use Test::Most qw&lt;defer_plan&gt;;
 use My::Tests;
 my $test_count = My::Tests-&gt;run;
 all_done($test_count);
</pre>
<p>Sometimes it's difficult to know the plan up front, but you can calculate the plan as your tests run. As a result, you want to defer the plan until the end of the test. Typically, the best you can do is this:</p>

<pre> use Test::More 'no_plan';
 use My::Tests;
 My::Tests-&gt;run;
</pre>
<p>But when you do that, &quot;Test::Builder&quot; merely asserts that the number of tests you <i>ran</i> is the number of tests. Until now, there was no way of asserting that the number of tests you <i>expected</i> is the number of tests unless you do so before any tests have run. This fixes that problem.</p> <h3>One-stop shopping</h3>
<p>We generally require the latest stable versions of various test modules. Why? Because they have bug fixes and new features. You don't want to have to keep remembering them, so periodically we'll release new versions of Test::Most just for bug fixes.</p> <h3>&quot;use ok&quot;</h3>
<p>We do not bundle Test::use::ok, though it's been requested. That's because &quot;use_ok&quot; is broken, but Test::use::ok is also subtly broken (and a touch harder to fix). See &lt;http://use.perl.org/~Ovid/journal/39859&gt; for more information.</p>
<p>If you want to test if you can use a module, just use it. If it fails, the test will still fail and that's the desired result.</p> <h2>RATIONALE</h2>
<p>People want more control over their test suites. Sometimes when you see hundreds of tests failing and whizzing by, you want the test suite to simply halt on the first failure. This module gives you that control.</p>
<p>As for the reasons for the four test modules chosen, I ran code over a local copy of the CPAN to find the most commonly used testing modules. Here's the top twenty as of January 2010 (the numbers are different because we're now counting distributions which use a given module rather than simply the number of times a module is used).</p>

<pre>    1   Test::More                          14111
    2   Test                                 1736
    3   Test::Exception                       744
    4   Test::Simple                          331
    5   Test::Pod                             328
    6   Test::Pod::Coverage                   274
    7   Test::Perl::Critic                    248
    8   Test::Base                            228
    9   Test::NoWarnings                      155
    10  Test::Distribution                    142
    11  Test::Kwalitee                        138
    12  Test::Deep                            128
    13  Test::Warn                            127
    14  Test::Differences                     102
    15  Test::Spelling                        101
    16  Test::MockObject                       87
    17  Test::Builder::Tester                  84
    18  Test::WWW::Mechanize::Catalyst         79
    19  Test::UseAllModules                    63
    20  Test::YAML::Meta                       61
</pre>
<p>Test::Most is number 24 on that list, if you're curious. See &lt;http://blogs.perl.org/users/ovid/2010/01/most-popular-testing-modules---january-2010.html&gt;.</p>
<p>The modules chosen seemed the best fit for what &quot;Test::Most&quot; is trying to do. As of 0.02, we've added Test::Warn by request. It's not in the top ten, but it's a great and useful module.</p> <h2>AUTHOR</h2>
<p>Curtis Poe, &quot;&lt;ovid at cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-test-extended at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-Most&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Test::Most
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Test-Most&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Test-Most&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Test-Most&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Test-Most&gt;</p> </li>
</ul> <h2>TODO</h2> <h3>Deferred plans</h3>
<p>Sometimes you don't know the number of tests you will run when you use &quot;Test::More&quot;. The plan() function allows you to delay specifying the plan, but you must still call it before the tests are run. This is an error:</p>

<pre> use Test::More;
 my $tests = 0;
 foreach my $test (
     my $count = run($test); # assumes tests are being run
     $tests += $count;
 }
 plan($tests);
</pre>
<p>The way around this is typically to use 'no_plan' and when the tests are done, &quot;Test::Builder&quot; merely sets the plan to the number of tests run. We'd like for the programmer to specify this number instead of letting &quot;Test::Builder&quot; do it. However, &quot;Test::Builder&quot; internals are a bit difficult to work with, so we're delaying this feature.</p> <h3>Cleaner <b>skip()</b></h3>
<pre> if ( $some_condition ) {
     skip $message, $num_tests;
 }
 else {
     # run those tests
 }
</pre>
<p>That would be cleaner and I might add it if enough people want it.</p> <h2>CAVEATS</h2>
<p>Because of how Perl handles arguments, and because diagnostics are not really part of the Test Anything Protocol, what actually happens internally is that we note that a test has failed and we throw an exception or bail out as soon as the <i>next</i> test is called (but before it runs). This means that its arguments are automatically evaluated before we can take action:</p>

<pre> use Test::Most qw&lt;no_plan die&gt;;
 ok $foo, 'Die if this fails';
 ok factorial(123456),
   '... but wait a loooong time before you throw an exception';
</pre> <h2>ACKNOWLEDGEMENTS</h2>
<p>Many thanks to &quot;perl-qa&quot; for arguing about this so much that I just went ahead and did it :)</p>
<p>Thanks to Aristotle for suggesting a better way to die or bailout.</p>
<p>Thanks to 'swillert' (&lt;http://use.perl.org/~swillert/&gt;) for suggesting a better implementation of my &quot;dumper explain&quot; idea (&lt;http://use.perl.org/~Ovid/journal/37004&gt;).</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>originally Copyright 2008 Curtis Poe</p>
<p>now maintained by David Cantrell, his changes Copyright 2026</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
