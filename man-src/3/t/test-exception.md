---
title: "Test::Exception(3)"
name: "test-exception"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-exception/"
description: "Test::Exception – Test exception-based code"
---

<p>Test::Exception – Test exception-based code</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::More tests =&gt; 5;
  use Test::Exception;
  # or if you don't need Test::More
  use Test::Exception tests =&gt; 5;
  # then...
  # Check that the stringified exception matches given regex
  throws_ok { $foo-&gt;method } qr/division by zero/, 'zero caught okay';
  # Check an exception of the given class (or subclass) is thrown
  throws_ok { $foo-&gt;method } 'Error::Simple', 'simple error thrown';
  
  # all Test::Exceptions subroutines are guaranteed to preserve the state 
  # of $@ so you can do things like this after throws_ok and dies_ok
  like $@, 'what the stringified exception should look like';
  # Check that something died - we do not care why
  dies_ok { $foo-&gt;method } 'expecting to die';
  # Check that something did not die
  lives_ok { $foo-&gt;method } 'expecting to live';
  # Check that a test runs without an exception
  lives_and { is $foo-&gt;method, 42 } 'method is 42';
  
  # or if you don't like prototyped functions
  
  throws_ok( sub { $foo-&gt;method }, qr/division by zero/,
      'zero caught okay' );
  throws_ok( sub { $foo-&gt;method }, 'Error::Simple', 
      'simple error thrown' );
  dies_ok( sub { $foo-&gt;method }, 'expecting to die' );
  lives_ok( sub { $foo-&gt;method }, 'expecting to live' );
  lives_and( sub { is $foo-&gt;method, 42 }, 'method is 42' );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a few convenience methods for testing exception based code. It is built with Test::Builder and plays happily with Test::More and friends.</p>
<p>If you are not already familiar with Test::More now would be the time to go take a look.</p>
<p>You can specify the test plan when you &quot;use Test::Exception&quot; in the same way as &quot;use Test::More&quot;. See Test::More for details.</p>
<p>NOTE: Test::Exception only checks for exceptions. It will ignore other methods of stopping program execution - including <b>exit()</b>. If you have an <b>exit()</b> in evalled code Test::Exception will not catch this with any of its testing functions.</p>
<p>NOTE: This module uses Sub::Uplevel and relies on overriding &quot;CORE::GLOBAL::caller&quot; to hide your test blocks from the call stack. If this use of global overrides concerns you, the Test::Fatal module offers a more minimalist alternative.</p>
<dl> 
<dt><b>throws_ok</b></dt> 
<dd>Tests to see that a specific exception is thrown. <b>throws_ok()</b> has two forms:  <pre>  throws_ok BLOCK REGEX, TEST_DESCRIPTION
  throws_ok BLOCK CLASS, TEST_DESCRIPTION
    </pre> <p>In the first form the test passes if the stringified exception matches the give regular expression. For example:</p>  <pre>    throws_ok { read_file( 'unreadable' ) } qr/No file/, 'no file';
    </pre> <p>If your perl does not support &quot;qr//&quot; you can also pass a regex-like string, for example:</p>  <pre>    throws_ok { read_file( 'unreadable' ) } '/No file/', 'no file';
    </pre> <p>The second form of <b>throws_ok()</b> test passes if the exception is of the same class as the one supplied, or a subclass of that class. For example:</p>  <pre>    throws_ok { $foo-&gt;bar } &quot;Error::Simple&quot;, 'simple error';
    </pre> <p>Will only pass if the &quot;bar&quot; method throws an Error::Simple exception, or a subclass of an Error::Simple exception.</p> <p>You can get the same effect by passing an instance of the exception you want to look for. The following is equivalent to the previous example:</p>  <pre>    my $SIMPLE = Error::Simple-&gt;new;
    throws_ok { $foo-&gt;bar } $SIMPLE, 'simple error';
    </pre> <p>Should a <b>throws_ok()</b> test fail it produces appropriate diagnostic messages. For example:</p>  <pre>    not ok 3 - simple error
    #     Failed test (test.t at line 48)
    # expecting: Error::Simple exception
    # found: normal exit
    </pre> <p>Like all other Test::Exception functions you can avoid prototypes by passing a subroutine explicitly:</p>  <pre>    throws_ok( sub {$foo-&gt;bar}, &quot;Error::Simple&quot;, 'simple error' );
    </pre> <p>A true value is returned if the test succeeds, false otherwise. On exit $@ is guaranteed to be the cause of death (if any).</p> <p>A description of the exception being checked is used if no optional test description is passed.</p> <p>NOTE: Remember when you &quot;die $string_without_a_trailing_newline&quot; perl will automatically add the current script line number, input line number and a newline. This will form part of the string that throws_ok regular expressions match against.</p> </dd> 
<dt><b>dies_ok</b></dt> 
<dd>Checks that a piece of code dies, rather than returning normally. For example:  <pre>    sub div {
        my ( $a, $b ) = @_;
        return $a / $b;
    };
    dies_ok { div( 1, 0 ) } 'divide by zero detected';
    # or if you don't like prototypes
    dies_ok( sub { div( 1, 0 ) }, 'divide by zero detected' );
    </pre> <p>A true value is returned if the test succeeds, false otherwise. On exit $@ is guaranteed to be the cause of death (if any).</p> <p>Remember: This test will pass if the code dies for any reason. If you care about the reason it might be more sensible to write a more specific test using <b>throws_ok()</b>.</p> <p>The test description is optional, but recommended.</p> </dd> 
<dt><b>lives_ok</b></dt> 
<dd>Checks that a piece of code doesn't die. This allows your test script to continue, rather than aborting if you get an unexpected exception. For example:  <pre>    sub read_file {
        my $file = shift;
        local $/;
        open my $fh, '&lt;', $file or die &quot;open failed ($!)\n&quot;;
        $file = &lt;FILE&gt;;
        return $file;
    };
    my $file;
    lives_ok { $file = read_file('test.txt') } 'file read';
    # or if you don't like prototypes
    lives_ok( sub { $file = read_file('test.txt') }, 'file read' );
    </pre> <p>Should a <b>lives_ok()</b> test fail it produces appropriate diagnostic messages. For example:</p>  <pre>    not ok 1 - file read
    #     Failed test (test.t at line 15)
    # died: open failed (No such file or directory)
    </pre> <p>A true value is returned if the test succeeds, false otherwise. On exit $@ is guaranteed to be the cause of death (if any).</p> <p>The test description is optional, but recommended.</p> </dd> 
<dt><b>lives_and</b></dt> 
<dd>Run a test that may throw an exception. For example, instead of doing:  <pre>  my $file;
  lives_ok { $file = read_file('answer.txt') } 'read_file worked';
  is $file, &quot;42&quot;, 'answer was 42';
    </pre> <p>You can use <b>lives_and()</b> like this:</p>  <pre>  lives_and { is read_file('answer.txt'), &quot;42&quot; } 'answer is 42';
  # or if you don't like prototypes
  lives_and(sub {is read_file('answer.txt'), &quot;42&quot;}, 'answer is 42');
    </pre> <p>Which is the same as doing</p>  <pre>  is read_file('answer.txt'), &quot;42\n&quot;, 'answer is 42';
    </pre> <p>unless &quot;read_file('answer.txt')&quot; dies, in which case you get the same kind of error as <b>lives_ok()</b></p>  <pre>  not ok 1 - answer is 42
  #     Failed test (test.t at line 15)
  # died: open failed (No such file or directory)
    </pre> <p>A true value is returned if the test succeeds, false otherwise. On exit $@ is guaranteed to be the cause of death (if any).</p> <p>The test description is optional, but recommended.</p> </dd>
</dl> <h2>SKIPPING TEST::EXCEPTION TESTS</h2>
<p>Sometimes we want to use Test::Exception tests in a test suite, but don't want to force the user to have Test::Exception installed. One way to do this is to skip the tests if Test::Exception is absent. You can do this with code something like this:</p>

<pre>  use strict;
  use warnings;
  use Test::More;
  
  BEGIN {
      eval &quot;use Test::Exception&quot;;
      plan skip_all =&gt; &quot;Test::Exception needed&quot; if $@;
  }
  
  plan tests =&gt; 2;
  # ... tests that need Test::Exception ...
</pre>
<p>Note that we load Test::Exception in a &quot;BEGIN&quot; block ensuring that the subroutine prototypes are in place before the rest of the test script is compiled.</p> <h2>BUGS</h2>
<p>There are some edge cases in Perl's exception handling where Test::Exception will miss exceptions thrown in DESTROY blocks. See the RT bug &lt;http://rt.cpan.org/Ticket/Display.html?id=24678&gt; for details, along with the t/edge-cases.t in the distribution test suite. These will be addressed in a future Test::Exception release.</p>
<p>If you find any more bugs please let me know by e-mail, or report the problem with &lt;http://rt.cpan.org/&gt;.</p> <h2>COMMUNITY</h2>
<dl> 
<dt>perl-qa</dt> 
<dd>If you are interested in testing using Perl I recommend you visit &lt;http://qa.perl.org/&gt; and join the excellent perl-qa mailing list. See &lt;http://lists.perl.org/showlist.cgi?name=perl-qa&gt; for details on how to subscribe.</dd> 
<dt>perlmonks</dt> 
<dd>You can find users of Test::Exception, including the module author, on &lt;http://www.perlmonks.org/&gt;. Feel free to ask questions on Test::Exception there.</dd> 
<dt>CPAN::Forum</dt> 
<dd>The CPAN Forum is a web forum for discussing Perl's CPAN modules. The Test::Exception forum can be found at &lt;http://www.cpanforum.com/dist/Test-Exception&gt;.</dd> 
<dt>AnnoCPAN</dt> 
<dd>AnnoCPAN is a web site that allows community annotations of Perl module documentation. The Test::Exception annotations can be found at &lt;http://annocpan.org/~ADIE/Test-Exception/&gt;.</dd>
</dl> <h2>TO DO</h2>
<p>If you think this module should do something that it doesn't (or does something that it shouldn't) please let me know.</p>
<p>You can see my current to do list at &lt;http://adrianh.tadalist.com/lists/public/15421&gt;, with an RSS feed of changes at &lt;http://adrianh.tadalist.com/lists/feed_public/15421&gt;.</p> <h2>ACKNOWLEDGMENTS</h2>
<p>Thanks to chromatic and Michael G Schwern for the excellent Test::Builder, without which this module wouldn't be possible.</p>
<p>Thanks to Adam Kennedy, Andy Lester, Aristotle Pagaltzis, Ben Prew, Cees Hek, Chris Dolan, chromatic, Curt Sampson, David Cantrell, David Golden, David Tulloh, David Wheeler, J. K. O'Brien, Janek Schleicher, Jim Keenan, Jos I. Boumans, Joshua ben Jore, Jost Krieger, Mark Fowler, Michael G Schwern, Nadim Khemir, Paul McCann, Perrin Harkins, Peter Rabbitson, Peter Scott, Ricardo Signes, Rob Muhlestein, Scott R. Godin, Steve Purkis, Steve, Tim Bunce, and various anonymous folk for comments, suggestions, bug reports and patches.</p> <h2>AUTHOR</h2>
<p>Adrian Howard &lt;adrianh@quietstars.com&gt;</p>
<p>If you can spare the time, please drop me a line if you find this module useful.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>&lt;http://del.icio.us/tag/Test::Exception&gt;</dt> 
<dd>Delicious links on Test::Exception.</dd> 
<dt>Test::Fatal</dt> 
<dd>A slightly different interface to testing exceptions, without overriding &quot;CORE::caller&quot;.</dd> 
<dt>Test::Warnings &amp; Test::Warn &amp; Test::NoWarnings</dt> 
<dd>Modules to help test warnings.</dd> 
<dt>Test::Builder</dt> 
<dd>Support module for building test libraries.</dd> 
<dt>Test::Simple &amp; Test::More</dt> 
<dd>Basic utilities for writing tests.</dd> 
<dt>&lt;http://qa.perl.org/test-modules.html&gt;</dt> 
<dd>Overview of some of the many testing modules available on CPAN.</dd> 
<dt>&lt;http://del.icio.us/tag/perl+testing&gt;</dt> 
<dd>Delicious links on perl testing.</dd>
</dl> <h2>LICENCE</h2>
<p>Copyright 2002-2007 Adrian Howard, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
