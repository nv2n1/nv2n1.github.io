---
title: "Test::Assertions(3)"
name: "test-assertions"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-assertions/"
description: "Test::Assertions – a simple set of building blocks for both unit and runtime testing"
---

<p>Test::Assertions – a simple set of building blocks for both unit and runtime testing</p> <h2>SYNOPSIS</h2>
<pre><code>        #ASSERT does nothing
        use Test::Assertions;
        
        #ASSERT warns "Assertion failure"...
        use Test::Assertions qw(warn);
        
        #ASSERT dies with "Assertion failure"...
        use Test::Assertions qw(die);
        
        #ASSERT warns "Assertion failure"... with stack trace
        use Test::Assertions qw(cluck);
        
        #ASSERT dies with "Assertion failure"... with stack trace
        use Test::Assertions qw(confess);
        
        #ASSERT prints ok/not ok
        use Test::Assertions qw(test);
        
        #Will cause an assertion failure
        ASSERT(1 == 0);
        
        #Optional message
        ASSERT(0 == 1, "daft");
        
        #Checks if coderef dies
        ASSERT(
                DIED( sub {die()} )
        );
        
        #Check if perl compiles OK
        ASSERT(
                COMPILES('program.pl')
        );
        
        #Deep comparisons
        ASSERT(
                EQUAL(\@a, \@b),
                "lists of widgets match"        # an optional message
        );
        ASSERT(
                EQUAL(\%a, \%b)
        );
        
        #Compare to a canned value
        ASSERT(
                EQUALS_FILE($foo, 'bar.dat'),
                "value matched stored value"
        );
        
        #Compare to a canned value (regex match using file contents as regex)
        ASSERT(
                MATCHES_FILE($foo, 'bar.regex')
        );
        
        #Compare file contents
        ASSERT(
                FILES_EQUAL('foo.dat', 'bar.dat')
        );
        
        #returns 'not ok for Foo::Bar Tests (1 errors in 3 tests)'
        ASSESS(
                 ['ok 1', 'not ok 2', 'A comment', 'ok 3'], 'Foo::Bar Tests', 0
        );
        
        #Collate results from another test script
        ASSESS_FILE("test.pl");
        
        #File routines
        $success = WRITE_FILE('bar.dat', 'hello world');
        ASSERT( WRITE_FILE('bar.dat', 'hello world'), 'file was written');
        $string = READ_FILE('example.out');
        ASSERT( READ_FILE('example.out'), 'file has content' );</code></pre><p>The helper routines don't need to be used inside ASSERT():</p><pre><code>        if ( EQUALS_FILE($string, $filename) ) {
                print "File hasn't changed - skipping\n";
        } else {
                my $rc = run_complex_process($string);
                print "File changed - string was reprocessed with result '$rc'\n";
        }
        
        ($boolean, $output) = COMPILES('file.pl');
        # or...
        my $string;
        ($boolean, $standard_output) = COMPILES('file.pl', 1, \$string);
        # $string now contains standard error, separate from $standard_output</code></pre><p>In test mode:</p><pre><code>        use Test::Assertions qw(test);
        plan tests =&gt; 4;
        plan tests;                                     #will attempt to deduce the number
        only (1,2);                                     #Only report ok/not ok for these tests
        ignore 2;                                       #Skip this test
        #In test/ok mode...
        use Test::Assertions qw(test/ok);
        ok(1);                                          #synonym for ASSERT</code></pre><h2>DESCRIPTION</h2>
<p>Test::Assertions provides a convenient set of tools for constructing tests, such as unit tests or run-time assertion checks (like C's ASSERT macro). Unlike some of the Test:: modules available on CPAN, Test::Assertions is not limited to unit test scripts; for example it can be used to check output is as expected within a benchmarking script. When it is used for unit tests, it generates output in the standard form for CPAN unit testing (under Test::Harness).</p>
<p>The package's import method is used to control the behaviour of ASSERT: whether it dies, warns, prints 'ok'/'not ok', or does nothing.</p>
<p>In 'test' mode the script also exports <b>plan()</b>, <b>only()</b> and <b>ignore()</b> functions. In 'test/ok' mode an <b>ok()</b> function is also exported for compatibility with Test/Test::Harness. The plan function attempts to count the number of tests if it isn't told a number (this works fine in simple test scripts but not in loops/subroutines). In either mode, a warning will be emitted if the planned number of tests is not the same as the number of tests actually run, e.g.</p>

<pre>        # Looks like you planned 2 tests but actually ran 1.
</pre> <h3>METHODS</h3>
<dl> 
<dt>plan $number_of_tests</dt> 
<dd>Specify the number of tests to expect. If $number_of_tests isn't supplied, ASSERTION tries to deduce the number itself by parsing the calling script and counting the number of calls to ASSERT. It also returns the number of tests, should you wish to make use of that figure at some point. In 'test' and 'test/ok' mode a warning will be emitted if the actual number of tests does not match the number planned, similar to Test::More.</dd> 
<dt>only(@test_numbers)</dt> 
<dd>Only display the results of these tests</dd> 
<dt>ignore(@test_numbers)</dt> 
<dd>Don't display the results of these tests</dd> 
<dt>ASSERT($bool, $comment)</dt> 
<dd>The workhorse function. Behaviour depends on how the module was imported. $comment is optional.</dd> 
<dt>ASSESS(@result_strings)</dt> 
<dd>Collate the results from a set of tests. In a scalar context returns a result string starting with &quot;ok&quot; or &quot;not ok&quot;; in a list context returns 1=pass or 0=fail, followed by a description.  <pre> ($bool, $desc) = ASSESS(@args)
    </pre> <p>is equivalent to</p>  <pre> ($bool, $desc) = INTERPRET(scalar ASSESS(@args))
    </pre> </dd> 
<dt>ASSESS_FILE($file, $verbose, $timeout)</dt> 
<dd> <pre> $verbose is an optional boolean
 default timeout is 60 seconds (0=never timeout)
    </pre> <p>In a scalar context returns a result string; in a list context returns 1=pass or 0=fail, followed by a description. The timeout uses <b>alarm()</b>, but has no effect on platforms which do not implement <b>alarm()</b>.</p> </dd> 
<dt>($bool, $desc) = INTERPRET($result_string)</dt> 
<dd>Inteprets a result string. $bool indicates 1=pass/0=fail; $desc is an optional description.</dd> 
<dt>$bool = EQUAL($item1, $item2)</dt> 
<dd>Deep comparison of 2 data structures (i.e. references to some kind of structure) or scalars.</dd> 
<dt>$bool = EQUALS_FILE($string, $filename)</dt> 
<dd>Compares a string with a canned value in a file.</dd> 
<dt>$bool = MATCHES_FILE($string, $regexfilename)</dt> 
<dd>Compares a value with a regex that is read from a file. The regex has the '^' anchor prepended and the '$' anchor appended, after being read in from the file. Handy if you have random numbers or dates in your output.</dd> 
<dt>$bool = FILES_EQUAL($filename1, $filename2)</dt> 
<dd>Test if 2 files' contents are identical</dd> 
<dt>$bool = DIED($coderef)</dt> 
<dd>Test if the coderef died</dd> 
<dt>COMPILES($filename, $strict, $scalar_reference)</dt> 
<dd>Test if the perl code in $filename compiles OK, like perl -c. If $strict is true, tests with the options -Mstrict -w. <p>In scalar context it returns 1 if the code compiled, 0 otherwise. In list context it returns the same boolean, followed by the output (that is, standard output and standard error <b>combined</b>) of the syntax check.</p> <p>If $scalar_reference is supplied and is a scalar reference then the standard output and standard error of the syntax check subprocess will be captured <b>separately</b>. Standard error will be put into this scalar - IO::CaptureOutput is loaded on demand to do this - and standard output will be returned as described above.</p> </dd> 
<dt>$contents = READ_FILE($filename)</dt> 
<dd>Reads the specified file and returns the contents. Returns undef if file cannot be read.</dd> 
<dt>$success = WRITE_FILE($filename, $contents)</dt> 
<dd>Writes the given contents to the specified file. Returns undef if file cannot be written.</dd>
</dl> <h2>OVERHEAD</h2>
<p>When Test::Assertions is imported with no arguments, ASSERT is aliased to an empty coderef. If this is still too much runtime overhead for you, you can use a constant to optimise out ASSERT statements at compile time. See the section on runtime testing in Test::Assertions::Manual for a discussion of overheads, some examples and some benchmark results.</p> <h2>DEPENDENCIES</h2>
<p>The following modules are loaded on demand:</p>

<pre> Carp
 File::Spec
 Test::More
 File::Compare
 IO::CaptureOutput
</pre> <h2>RELATED MODULES</h2>
<dl> 
<dt>Test and Test::Simple</dt> 
<dd>Minimal unit testing modules</dd> 
<dt>Test::More</dt> 
<dd>Richer unit testing toolkit compatible with Test and Test::Simple</dd> 
<dt>Carp::Assert</dt> 
<dd>Runtime testing toolkit</dd>
</dl> <h2>TODO</h2>
<pre>        - Declare ASSERT() with :assertions attribute in versions of perl &gt;= 5.9
          so it can be optimised away at runtime. It should be possible to declare
          the attribute conditionally in a BEGIN block (with eval) for backwards
          compatibility
</pre> <h2>SEE ALSO</h2>
<p>Test::Assertions::Manual - A guide to using Test::Assertions</p> <h2>VERSION</h2>
<p>$Revision: 1.54 $ on $Date: 2006/08/07 10:44:42 $ by $Author: simonf $</p> <h2>AUTHOR</h2>
<p>John Alden with additions from Piers Kent and Simon Flack &lt;cpan _at_ bbc _dot_ co _dot_ uk&gt;</p> <h2>COPYRIGHT</h2>
<p>(c) BBC 2005. This program is free software; you can redistribute it and/or modify it under the GNU GPL.</p>
<p>See the file COPYING in this distribution, or http://www.gnu.org/licenses/gpl.txt</p>
