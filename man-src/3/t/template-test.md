---
title: "Template::Test(3)"
name: "template-test"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-test/"
description: "Template::Test – Module for automating TT2 test scripts"
---

<p>Template::Test – Module for automating TT2 test scripts</p> <h2>SYNOPSIS</h2>
<pre><code>    use Template::Test;
    $Template::Test::DEBUG = 0;   # set this true to see each test running
    $Template::Test::EXTRA = 2;   # 2 extra tests follow test_expect()...
    # ok() can be called any number of times before test_expect
    ok( $true_or_false )
    # test_expect() splits $input into individual tests, processes each
    # and compares generated output against expected output
    test_expect($input, $template, \%replace );
    # $input is text or filehandle (e.g. DATA section after __END__)
    test_expect( $text );
    test_expect( \*DATA );
    # $template is a Template object or configuration hash
    my $template_cfg = { ... };
    test_expect( $input, $template_cfg );
    my $template_obj = Template-&gt;new($template_cfg);
    test_expect( $input, $template_obj );
    # $replace is a hash reference of template variables
    my $replace = {
        a =&gt; 'alpha',
        b =&gt; 'bravo'
    };
    test_expect( $input, $template, $replace );
    # ok() called after test_expect should be declared in $EXTRA (2)
    ok( $true_or_false )
    ok( $true_or_false )</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Template::Test&quot; module defines the <b>test_expect()</b> and other related subroutines which can be used to automate test scripts for the Template Toolkit. See the numerous tests in the <i>t</i> sub-directory of the distribution for examples of use.</p>
<p>Template::Test uses Test::Builder internally, making it compatible with Test::More, subtests, and other Test::Builder-based modules.</p> <h2>PACKAGE SUBROUTINES</h2> <h3><b>test_expect()</b></h3>
<p>The test_expect() subroutine splits an input document into a number of separate tests, processes each one using the Template Toolkit and then compares the generated output against an expected output, also specified in the input document. It generates the familiar &quot;ok&quot;/&quot;not ok&quot; output compatible with &quot;Test::Harness&quot;.</p>
<p>The test input should be specified as a text string or a reference to a filehandle (e.g. &quot;GLOB&quot; or &quot;IO::Handle&quot;) from which it can be read. In particular, this allows the test input to be placed after the &quot;__END__&quot; marker and read via the &quot;DATA&quot; filehandle.</p>

<pre>    use Template::Test;
    test_expect(\*DATA);
    __END__
    # this is the first test (this is a comment)
    -- test --
    blah blah blah [% foo %]
    -- expect --
    blah blah blah value_of_foo
    # here's the second test (no surprise, so is this)
    -- test --
    more blah blah [% bar %]
    -- expect --
    more blah blah value_of_bar
</pre>
<p>Blank lines between test sections are generally ignored. Any line starting with &quot;#&quot; is treated as a comment and is ignored.</p>
<p>The second and third parameters to test_expect() are optional. The second may be either a reference to a Template object which should be used to process the template fragments, or a reference to a hash array containing configuration values which should be used to instantiate a new Template object.</p>

<pre>    # pass reference to config hash
    my $config = {
        INCLUDE_PATH =&gt; '/here/there:/every/where',
        POST_CHOMP   =&gt; 1,
    };
    test_expect(\*DATA, $config);
    # or create Template object explicitly
    my $template = Template-&gt;new($config);
    test_expect(\*DATA, $template);
</pre>
<p>The third parameter may be used to reference a hash array of template variable which should be defined when processing the tests. This is passed to the Template <b>process()</b> method.</p>

<pre>    my $replace = {
        a =&gt; 'alpha',
        b =&gt; 'bravo',
    };
    test_expect(\*DATA, $config, $replace);
</pre>
<p>The second parameter may be left undefined to specify a default Template configuration.</p>

<pre>    test_expect(\*DATA, undef, $replace);
</pre>
<p>For testing the output of different Template configurations, a reference to a list of named Template objects also may be passed as the second parameter.</p>

<pre>    my $tt1 = Template-&gt;new({ ... });
    my $tt2 = Template-&gt;new({ ... });
    my @tts = [ one =&gt; $tt1, two =&gt; $tt1 ];
</pre>
<p>The first object in the list is used by default. Other objects may be switched in with a '&quot;-- use $name --&quot;' marker. This should immediately follow a '&quot;-- test --&quot;' line. That object will then be used for the rest of the test, or until a different object is selected.</p>

<pre>    -- test --
    -- use one --
    [% blah %]
    -- expect --
    blah, blah
    -- test --
    still using one...
    -- expect --
    ...
    -- test --
    -- use two --
    [% blah %]
    -- expect --
    blah, blah, more blah
</pre>
<p>The test_expect() sub counts the number of tests, and then calls <b>ntests()</b> to generate the familiar &quot;&quot;1..$ntests\n&quot;&quot; test harness line. Each test defined generates two test numbers. The first indicates that the input was processed without error, and the second that the output matches that expected.</p>
<p>Additional test may be run before test_expect() by calling <b>ok()</b>. These test results are cached until <b>ntests()</b> is called and the final number of tests can be calculated. Then, the &quot;&quot;1..$ntests&quot;&quot; line is output, along with &quot;&quot;ok $n&quot;&quot; / &quot;&quot;not ok $n&quot;&quot; lines for each of the cached test result. Subsequent calls to <b>ok()</b> then generate an output line immediately.</p>

<pre>    my $something = SomeObject-&gt;new();
    ok( $something );
    my $other = AnotherThing-&gt;new();
    ok( $other );
    test_expect(\*DATA);
</pre>
<p>If any tests are to follow after test_expect() is called then these should be pre-declared by setting the $EXTRA package variable. This value (default: 0) is added to the grand total calculated by <b>ntests()</b>. The results of the additional tests are also registered by calling <b>ok()</b>.</p>

<pre>    $Template::Test::EXTRA = 2;
    # can call ok() any number of times before test_expect()
    ok( $did_that_work );
    ok( $make_sure );
    ok( $dead_certain );
    # &lt;some&gt; number of tests...
    test_expect(\*DATA, $config, $replace);
    # here's those $EXTRA tests
    ok( defined $some_result &amp;&amp; ref $some_result eq 'ARRAY' );
    ok( $some_result-&gt;[0] eq 'some expected value' );
</pre>
<p>If you don't want to call test_expect() at all then you can call ntests($n) to declare the number of tests and generate the test header line. After that, simply call <b>ok()</b> for each test passing a true or false values to indicate that the test passed or failed.</p>

<pre>    ntests(2);
    ok(1);
    ok(0);
</pre>
<p>If you're really lazy, you can just call <b>ok()</b> and not bother declaring the number of tests at all. All tests results will be cached until the end of the script and then printed in one go before the program exits.</p>

<pre>    ok( $x );
    ok( $y );
</pre>
<p>You can identify only a specific part of the input file for testing using the '&quot;-- start --&quot;' and '&quot;-- stop --&quot;' markers. Anything before the first '&quot;-- start --&quot;' is ignored, along with anything after the next '&quot;-- stop --&quot;' marker.</p>

<pre>    -- test --
    this is test 1 (not performed)
    -- expect --
    this is test 1 (not performed)
    -- start --
    -- test --
    this is test 2
    -- expect --
    this is test 2
    -- stop --
    ...
</pre> <h3><b>ntests()</b></h3>
<p>Subroutine used to specify how many tests you're expecting to run.</p> <h3>ok($test)</h3>
<p>Generates an &quot;&quot;ok $n&quot;&quot; or &quot;&quot;not ok $n&quot;&quot; message if $test is true or false.</p> <h3>not_ok($test)</h3>
<p>The logical inverse of <b>ok()</b>. Prints an &quot;&quot;ok $n&quot;&quot; message is $test is <i>false</i> and vice-versa.</p> <h3><b>callsign()</b></h3>
<p>For historical reasons and general utility, the module also defines a callsign() subroutine which returns a hash mapping the letters &quot;a&quot; to &quot;z&quot; to their phonetic alphabet equivalent (e.g. radio callsigns). This is used by many of the test scripts as a known source of variable values.</p>

<pre>    test_expect(\*DATA, $config, callsign());
</pre> <h3><b>banner()</b></h3>
<p>This subroutine prints a simple banner including any text passed as parameters. The $DEBUG variable must be set for it to generate any output.</p>

<pre>    banner('Testing something-or-other');
</pre>
<p>example output:</p>

<pre>    #------------------------------------------------------------
    # Testing something-or-other (27 tests completed)
    #------------------------------------------------------------
</pre> <h2>PACKAGE VARIABLES</h2> <h3>$DEBUG</h3>
<p>The $DEBUG package variable can be set to enable debugging mode.</p> <h3>$PRESERVE</h3>
<p>The $PRESERVE package variable can be set to stop the <b>test_expect()</b> from converting newlines in the output and expected output into the literal strings '\n'.</p> <h2>HISTORY</h2>
<p>This module started its butt-ugly life as the &quot;t/texpect.pl&quot; script. It was cleaned up to became the &quot;Template::Test&quot; module some time around version 0.29. It underwent further cosmetic surgery for version 2.00 but still retains some remarkable rear-end resemblances.</p>
<p>Since version 3.200, this module uses Test::Builder internally, making it compatible with Test::More, subtests, and other Test::Builder-based test infrastructure.</p> <h2>BUGS / KNOWN &quot;FEATURES&quot;</h2>
<p>Imports all methods by default. This is generally a Bad Thing, but this module is only used in test scripts (i.e. at build time) so a) we don't really care and b) it saves typing.</p>
<p>The line splitter may be a bit dumb, especially if it sees lines like &quot;-- this --&quot; that aren't supposed to be special markers. So don't do that.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2022 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template, Test::Builder</p>
