---
title: "Badger::Test(3)"
name: "badger-test"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-test/"
description: "Badger::Test – test module"
---

<p>Badger::Test – test module</p> <h2>SYNOPSIS</h2>
<pre><code>    use Badger::Test
        tests =&gt; 8,
        debug =&gt; 'My::Badger::Module Your::Badger::Module',
        args  =&gt; \@ARGV;
    # -d in @ARGV will enable $DEBUG for My::Badger::Module
    # and Your::Badger::Module, as well as exporting a $DEBUG
    # flag here. -c will enable colour mode.
    # e.g.   $ perl t/test.t -d -c
    ok( $bool, 'Test passes if $bool true' );
    is( $one, $two, 'Test passes if $one eq $two' );
    isnt( $one, $two, 'Test passes if $one ne $two' );
    like( $one, qr/regex/, 'Test passes if $one =~ /regex/' );
    unlike( $one, qr/regex/, 'Test passes if $one !~ /regex/' );
    pass('This test always passes');
    fail('This test always fails');</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a simple test framework in the style of Test::Simple or Test::More. As well as the usual <b>plan()</b>, <b>ok()</b>, <b>is()</b>, <b>isnt()</b> and other subroutines you would expect to find, it also implements a number of import hooks to enable certain Badger-specific features.</p> <h2>EXPORTED SUBROUTINES</h2>
<p>The &quot;Badger::Test&quot; module exports the following subroutines, similar to those found in Test::Simple or Test::More.</p> <h3>plan($tests)</h3>
<p>Specify how many tests you plan to run. You can also specify this using the tests import hook.</p>

<pre>    plan(1);
</pre> <h3>ok($flag, $name)</h3>
<p>Report on the success or failure of a test:</p>

<pre>    ok(1, 'This is good');
    ok(0, 'This is bad');
</pre> <h3>is($this, $that, $name)</h3>
<p>Test if the first two arguments are equal.</p>

<pre>    is($this, $that, &quot;This and that are equal&quot;);
</pre> <h3>isnt($this, $that, $name)</h3>
<p>Test if the first two arguments are not equal.</p>

<pre>    isnt($this, $that, &quot;This and that are equal&quot;);
</pre> <h3>like($text, qr/regex/, $name)</h3>
<p>Test if the first argument is matched by the regex passed as the second argument.</p>

<pre>    like($this, qr/like that/i, &quot;This and that are alike&quot;);
</pre> <h3>unlike($text, qr/regex/, $name)</h3>
<p>Test if the first argument is not matched by the regex passed as the second argument.</p>

<pre>    unlike($this, qr/like that/i, &quot;This and that are unalike&quot;);
</pre> <h3>pass($name)</h3>
<p>Pass a test.</p>

<pre>    pass('Module Loaded');
</pre> <h3>fail($name)</h3>
<p>Fail a test.</p>

<pre>    fail('Stonehenge in danger of being crushed by a dwarf');
</pre> <h3>skip($reason)</h3>
<p>Skip a single test.</p>

<pre>    skip(&quot;That's just nit-picking isn't it?&quot;);
</pre> <h3>skip_all($reason)</h3>
<p>Skip all tests. This should be called instead of <b>plan()</b></p>

<pre>    skip_all(&quot;We don't have that piece of scenery any more&quot;);
</pre> <h3>skip_some($number,$reason)</h3>
<p>Skip a number of tests.</p>

<pre>    skip_some(11, &quot;Hugeness of object understated&quot;);
</pre> <h3>skip_rest($reason)</h3>
<p>Skip any remaining tests.</p>

<pre>    skip_rest(&quot;Should have made a big thing out of it&quot;);
</pre> <h2>CLASS METHODS</h2>
<p>The &quot;Badger::Test&quot; module defines the following class methods to access and/or configure the test framework.</p> <h3><b>tests()</b></h3>
<p>This class method can be used to set the number of tests. It does the same thing as the <b>plan()</b> subroutine.</p>

<pre>    Badger::Test-&gt;tests(42);
</pre> <h3><b>manager()</b></h3>
<p>Method to get or set the name of the backend test manager object class. This is defined in the $MANAGER package variable. The default manager is Badger::Test::Manager.</p>

<pre>    # defining a custom manager class
    Badger::Test-&gt;manager('My::Test::Manager');
</pre> <h3>args(@args)</h3>
<p>This method can be used to set various testing options from command line arguments. It is typically called via the args import option.</p>

<pre>    use Badger::Test
        debug =&gt; 'My::Module',
        args  =&gt; \@ARGV,
        tests =&gt; 42;
</pre>
<p>The method parses the arguments looking for the following options:</p>

<pre>    -d      --debug             Enable debugging
    -t      --trace             Enable stack tracing
    -c      --colour/--color    Enable colour output
    -s      --summary           Display summary of test results
    -h      --help              This help summary
</pre>
<p>Arguments can be passed as a list or reference to a list.</p>

<pre>    Badger::Test-&gt;args(@ARGV);      # either
    Badger::Test-&gt;args(\@ARGV);     # or
</pre>
<p>Any of the arguments listed above appearing at the start of the list will be removed from the list and acted upon. Processing will end as soon as an unrecognised argument is encountered.</p> <h3><b>summary()</b></h3>
<p>Prints a summary of the test results. Delegates to Badger::Test::Manager method of the same name.</p> <h3><b>colour()</b></h3>
<p>Method to enable or disable colour output.</p>

<pre>    Badger::Test-&gt;colour(1);        # technicolor
    Badger::Test-&gt;colour(0);        # monochrome
</pre> <h3><b>color()</b></h3>
<p>An alias for <b>colour()</b>.</p> <h3>debug_modules($modules)</h3>
<p>This method can be called to define one or more modules that should have their $DEBUG flag enabled when running in debug mode (i.e. with the &quot;-d&quot; command line option). This method is called by the debug import hook.</p>

<pre>    Badger::Test-&gt;debug('My::Badger::Module');
</pre>
<p>Multiple modules can be specified in a single string or by reference to a list.</p>

<pre>    # whitespace-delimited string
    Badger::Test-&gt;debug('My::Badger::Module Your::Badger::Module');
    # list reference
    Badger::Test-&gt;debug(['My::Badger::Module', 'Your::Badger::Module']);
</pre>
<p>This method simply stores the list of modules in the $DEBUG_MODULES package variable for the <b>debugging()</b> method to use.</p> <h3>debugging($flag)</h3>
<p>This method enables or disables debugging for all modules named in the $DEBUG_MODULES list. It also sets the internal $DEBUG flag.</p>

<pre>    Badger::Test-&gt;debugging(1);         # enable debugging
    Badger::Test-&gt;debugging(0);         # disable debugging
</pre> <h3>trace($flag)</h3>
<p>This method enables or disables stack tracing in the Badger::Exception module.</p> <h3>all($flag)</h3>
<p>This method enables or disables the internal $ALL flag. It is called by the <b>args()</b> method when the &quot;-a&quot; or &quot;-all&quot; command line argument is specified. When the flag is set, it forces all tests to be run regardless of any if_env conditions.</p> <h3><b>help()</b></h3>
<p>This method returns the help text display when help is requested with the &quot;-h&quot; or &quot;--help&quot; command line options. See <b>args()</b> for further details.</p> <h2>IMPORT HOOKS</h2>
<p>The following import hooks are provided to allow you to load and configure the &quot;Badger::Test&quot; module in one fell swoop.</p> <h3>tests</h3>
<p>Specify the number of tests. Does the same thing as calling the <b>plan()</b> subroutine or <b>tests()</b> class method.</p>

<pre>    use Badger::Test
        tests =&gt; 42;
</pre> <h3>manager</h3>
<p>An import hook to define a different test manager module. See the <b>manager()</b> method.</p>

<pre>    use My::Test::Manager;
    use Badger::Test
        manager =&gt; 'My::Test::Manager';
</pre> <h3>colour</h3>
<p>An import hook to enable colour mode. See the <b>colour()</b> method.</p>

<pre>    use Badger::Test
        colour =&gt; 1;
</pre> <h3>color</h3>
<p>An alias for colour</p> <h3>args</h3>
<p>This import hook can be used to feed the command line arguments to the <b>args()</b> method so that &quot;-d&quot; and &quot;-c&quot; enable debugging and colour moes, respectively.</p>

<pre>    use Badger::Test
        args =&gt; \@ARGV;
</pre> <h3>debug</h3>
<p>An import hook to associate a list of module with our debugging mode. See the <b>debug()</b> method.</p>

<pre>    use Badger::Test
        debug =&gt; 'My::Badger::Module Your Badger::Module',
        args  =&gt; \@ARGV;
</pre> <h3>if_env</h3>
<p>This import hook can be used to automatically skip all the tests in a script unless a specific environment variable (or any from a list of variables) is defined. This is typically used to prevent certain test scripts from being run by end users (e.g. Pod coverage/kwalitee test scripts).</p>

<pre>    use Badger::Test
        tests  =&gt; 5,
        args   =&gt; \@ARGV,
        if_env =&gt; 'RELEASE_TESTING AUTOMATED_TESTING';
</pre>
<p>In this example the tests will only be run if either of the &quot;RELEASE_TESTING&quot; or &quot;AUTOMATED_TESTING&quot; environment variables is set. However, specifying the &quot;-a&quot; or &quot;--all&quot; command line option will force all tests to be run regardless.</p>

<pre>    $ perl t/pod_coverage.t --all
</pre> <h2>PACKAGE VARIABLES</h2> <h3>$MANAGER</h3>
<p>This package variable stores the name of the manager class, Badger::Test::Manager by default.</p> <h3>$DEBUG</h3>
<p>The $DEBUG package variable holds the name(s) of module(s) for which debugging should be enabled, as defined via the <b>debug()</b> method.</p> <h3>$DEBUGGING</h3>
<p>Flag set true or false to indicate debugging mode is enabled or disabled. As set by the <b>debugging()</b> method.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2009 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Badger::Test::Manager, Test::Simple, Test::More.</p>
