---
title: "Test::Builder::Tester(3)"
name: "test-builder-tester"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-builder-tester/"
description: "Test::Builder::Tester – test testsuites that have been built with Test::Builder"
---

<p>Test::Builder::Tester – test testsuites that have been built with Test::Builder</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::Builder::Tester tests =&gt; 1;
    use Test::More;
    test_out("not ok 1 - foo");
    test_fail(+1);
    fail("foo");
    test_test("fail works");</code></pre><h2>DESCRIPTION</h2>
<p>A module that helps you test testing modules that are built with Test::Builder.</p>
<p>The testing system is designed to be used by performing a three step process for each test you wish to test. This process starts with using &quot;test_out&quot; and &quot;test_err&quot; in advance to declare what the testsuite you are testing will output with Test::Builder to stdout and stderr.</p>
<p>You then can run the test(s) from your test suite that call Test::Builder. At this point the output of Test::Builder is safely captured by Test::Builder::Tester rather than being interpreted as real test output.</p>
<p>The final stage is to call &quot;test_test&quot; that will simply compare what you predeclared to what Test::Builder actually outputted, and report the results back with a &quot;ok&quot; or &quot;not ok&quot; (with debugging) to the normal output.</p> <h3>Functions</h3>
<p>These are the six methods that are exported as default.</p>
<dl> 
<dt>test_out</dt> 
 
<dt>test_err</dt> 
<dd>Procedures for predeclaring the output that your test suite is expected to produce until &quot;test_test&quot; is called. These procedures automatically assume that each line terminates with &quot;\n&quot;. So  <pre>   test_out(&quot;ok 1&quot;,&quot;ok 2&quot;);
    </pre> <p>is the same as</p>  <pre>   test_out(&quot;ok 1\nok 2&quot;);
    </pre> <p>which is even the same as</p>  <pre>   test_out(&quot;ok 1&quot;);
   test_out(&quot;ok 2&quot;);
    </pre> <p>Once &quot;test_out&quot; or &quot;test_err&quot; (or &quot;test_fail&quot; or &quot;test_diag&quot;) have been called, all further output from Test::Builder will be captured by Test::Builder::Tester. This means that you will not be able perform further tests to the normal output in the normal way until you call &quot;test_test&quot; (well, unless you manually meddle with the output filehandles)</p> </dd> 
<dt>test_fail</dt> 
<dd>Because the standard failure message that Test::Builder produces whenever a test fails will be a common occurrence in your test error output, and because it has changed between Test::Builder versions, rather than forcing you to call &quot;test_err&quot; with the string all the time like so  <pre>    test_err(&quot;# Failed test ($0 at line &quot;.line_num(+1).&quot;)&quot;);
    </pre> <p>&quot;test_fail&quot; exists as a convenience function that can be called instead. It takes one argument, the offset from the current line that the line that causes the fail is on.</p>  <pre>    test_fail(+1);
    </pre> <p>This means that the example in the synopsis could be rewritten more simply as:</p>  <pre>   test_out(&quot;not ok 1 - foo&quot;);
   test_fail(+1);
   fail(&quot;foo&quot;);
   test_test(&quot;fail works&quot;);
    </pre> </dd> 
<dt>test_diag</dt> 
<dd>As most of the remaining expected output to the error stream will be created by Test::Builder's &quot;diag&quot; function, Test::Builder::Tester provides a convenience function &quot;test_diag&quot; that you can use instead of &quot;test_err&quot;. <p>The &quot;test_diag&quot; function prepends comment hashes and spacing to the start and newlines to the end of the expected output passed to it and adds it to the list of expected error output. So, instead of writing</p>  <pre>   test_err(&quot;# Couldn't open file&quot;);
    </pre> <p>you can write</p>  <pre>   test_diag(&quot;Couldn't open file&quot;);
    </pre> <p>Remember that Test::Builder's diag function will not add newlines to the end of output and test_diag will. So to check</p>  <pre>   Test::Builder-&gt;new-&gt;diag(&quot;foo\n&quot;,&quot;bar\n&quot;);
    </pre> <p>You would do</p>  <pre>  test_diag(&quot;foo&quot;,&quot;bar&quot;)
    </pre> <p>without the newlines.</p> </dd> 
<dt>test_test</dt> 
<dd>Actually performs the output check testing the tests, comparing the data (with &quot;eq&quot;) that we have captured from Test::Builder against what was declared with &quot;test_out&quot; and &quot;test_err&quot;. <p>This takes name/value pairs that affect how the test is run.</p> </dd>
</dl> <dl> 
<dt>title (synonym 'name', 'label')</dt> 
<dd>The name of the test that will be displayed after the &quot;ok&quot; or &quot;not ok&quot;.</dd> 
<dt>skip_out</dt> 
<dd>Setting this to a true value will cause the test to ignore if the output sent by the test to the output stream does not match that declared with &quot;test_out&quot;.</dd> 
<dt>skip_err</dt> 
<dd>Setting this to a true value will cause the test to ignore if the output sent by the test to the error stream does not match that declared with &quot;test_err&quot;.</dd>
</dl> <p>As a convenience, if only one argument is passed then this argument is assumed to be the name of the test (as in the above examples.)</p>
<p>Once &quot;test_test&quot; has been run test output will be redirected back to the original filehandles that Test::Builder was connected to (probably STDOUT and STDERR,) meaning any further tests you run will function normally and cause success/errors for Test::Harness.</p> <dl> 
<dt>line_num</dt> 
<dd>A utility function that returns the line number that the function was called on. You can pass it an offset which will be added to the result. This is very useful for working out the correct text of diagnostic functions that contain line numbers. <p>Essentially this is the same as the &quot;__LINE__&quot; macro, but the line_num(+3) idiom is arguably nicer.</p> </dd>
</dl>
<p>In addition to the six exported functions there exists one function that can only be accessed with a fully qualified function call.</p>
<dl> 
<dt>color</dt> 
<dd>When &quot;test_test&quot; is called and the output that your tests generate does not match that which you declared, &quot;test_test&quot; will print out debug information showing the two conflicting versions. As this output itself is debug information it can be confusing which part of the output is from &quot;test_test&quot; and which was the original output from your original tests. Also, it may be hard to spot things like extraneous whitespace at the end of lines that may cause your test to fail even though the output looks similar. <p>To assist you &quot;test_test&quot; can colour the background of the debug information to disambiguate the different types of output. The debug output will have its background coloured green and red. The green part represents the text which is the same between the executed and actual output, the red shows which part differs.</p> <p>The &quot;color&quot; function determines if colouring should occur or not. Passing it a true or false value will enable or disable colouring respectively, and the function called with no argument will return the current setting.</p> <p>To enable colouring from the command line, you can use the Text::Builder::Tester::Color module like so:</p>  <pre>   perl -Mlib=Text::Builder::Tester::Color test.t
    </pre> <p>Or by including the Test::Builder::Tester::Color module directly in the PERL5LIB.</p> </dd>
</dl> <h2>BUGS</h2>
<p>Test::Builder::Tester does not handle plans well. It has never done anything special with plans. This means that plans from outside Test::Builder::Tester will affect Test::Builder::Tester, worse plans when using Test::Builder::Tester will affect overall testing. At this point there are no plans to fix this bug as people have come to depend on it, and Test::Builder::Tester is now discouraged in favor of Test2::API::intercept(). See &lt;https://github.com/Test-More/test-more/issues/667&gt;</p>
<p>Calls &quot;Test::Builder-&gt;no_ending&quot; turning off the ending tests. This is needed as otherwise it will trip out because we've run more tests than we strictly should have and it'll register any failures we had that we were testing for as real failures.</p>
<p>The color function doesn't work unless Term::ANSIColor is compatible with your terminal. Additionally, Win32::Console::ANSI must be installed on windows platforms for color output.</p>
<p>Bugs (and requests for new features) can be reported to the author though GitHub: &lt;https://github.com/Test-More/test-more/issues&gt;</p> <h2>AUTHOR</h2>
<p>Copyright Mark Fowler &lt;mark@twoshortplanks.com&gt; 2002, 2004.</p>
<p>Some code taken from Test::More and Test::Catch, written by Michael G Schwern &lt;schwern@pobox.com&gt;. Hence, those parts Copyright Micheal G Schwern 2001. Used and distributed with permission.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>NOTES</h2>
<p>Thanks to Richard Clamp &lt;richardc@unixbeard.net&gt; for letting me use his testing system to try this module out on.</p> <h2>SEE ALSO</h2>
<p>Test::Builder, Test::Builder::Tester::Color, Test::More.</p>
