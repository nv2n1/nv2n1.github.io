---
title: "Apache::TestRunPHP(3)"
name: "apache-testrunphp"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-testrunphp/"
description: "Apache::TestRunPHP – configure and run a PHP-based test suite"
---

<p>Apache::TestRunPHP – configure and run a PHP-based test suite</p> <h2>SYNOPSIS</h2>
<pre><code>  use Apache::TestRunPHP;
  Apache::TestRunPHP-&gt;new-&gt;run(@ARGV);</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Apache::TestRunPHP&quot; package controls the configuration and running of the test suite for PHP-based tests. It's a subclass of &quot;Apache::TestRun&quot; and similar in function to &quot;Apache::TestRunPerl&quot;.</p>
<p>Refer to the &quot;Apache::TestRun&quot; manpage for information on the available API.</p> <h2>EXAMPLE</h2>
<p>&quot;TestRunPHP&quot; works almost identially to &quot;TestRunPerl&quot;, but in case you are new to &quot;Apache-Test&quot; here is a quick getting started guide. be sure to see the links at the end of this document for places to find additional details.</p>
<p>because &quot;Apache-Test&quot; is a Perl-based testing framework we start from a &quot;Makefile.PL&quot;, which should have the following lines (in addition to the standard &quot;Makefile.PL&quot; parts):</p>

<pre>  use Apache::TestMM qw(test clean);
  use Apache::TestRunPHP ();
  Apache::TestMM::filter_args();
  Apache::TestRunPHP-&gt;generate_script();
</pre>
<p>generate_script() will create a script named &quot;t/TEST&quot;, the gateway to the Perl testing harness and what is invoked when you call &quot;make test&quot;. filter_args() accepts some &quot;Apache::Test&quot;-specific arguments and passes them along. for example, to point to a specific &quot;httpd&quot; installation you would invoke &quot;Makefile.PL&quot; as follows</p>

<pre>  $ perl Makefile.PL -httpd /my/local/apache/bin/httpd
</pre>
<p>and &quot;/my/local/apache/bin/httpd&quot; will be propagated throughout the rest of the process. note that PHP needs to be active within Apache prior to configuring the test framework as shown above, either by virtue of PHP being compiled into the &quot;httpd&quot; binary statically or through an active &quot;LoadModule&quot; statement within the configuration located in &quot;/my/local/apache/conf/httpd.conf&quot;. Other required modules are the (very common) mod_alias and mod_env.</p>
<p>now, like with &quot;Apache::TestRun&quot; and &quot;Apache::TestRunPerl&quot;, you can place client-side Perl test scripts under &quot;t/&quot;, such as &quot;t/01basic.t&quot;, and &quot;Apache-Test&quot; will run these scripts when you call &quot;make test&quot;. however, what makes &quot;Apache::TestRunPHP&quot; unique is some added magic specifically tailored to a PHP environment. here are the mechanics.</p>
<p>&quot;Apache::TestRunPHP&quot; will look for PHP test scripts in that match the following pattern</p>

<pre>  t/response/TestFoo/bar.php
</pre>
<p>where &quot;Foo&quot; and &quot;bar&quot; can be anything you like, and &quot;t/response/Test*&quot; is case sensitive. when this format is adhered to, &quot;Apache::TestRunPHP&quot; will create an associated Perl test script called &quot;t/foo/bar.t&quot;, which will be executed when you call &quot;make test&quot;. all &quot;bar.t&quot; does is issue a simple GET to &quot;bar.php&quot;, leaving the actual testing to &quot;bar.php&quot;. in essence, you can forget that &quot;bar.t&quot; even exists.</p>
<p>what does &quot;bar.php&quot; look like? here is an example:</p>

<pre>  &lt;?php
    print &quot;1..1\n&quot;;
    print &quot;ok 1\n&quot;
  ?&gt;
</pre>
<p>if it looks odd, that's ok because it is. I could explain to you exactly what this means, but it isn't important to understand the gory details. instead, it is sufficient to understand that when &quot;Apache::Test&quot; calls &quot;bar.php&quot; it feeds the results directly to &quot;Test::Harness&quot;, a module that comes with every Perl installation, and &quot;Test::Harness&quot; expects what it receives to be formatted in a very specific way. by itself, all of this is pretty useless, so &quot;Apache::Test&quot; provides PHP testers with something much better. here is a much better example:</p>

<pre>  &lt;?php
    # import the Test::More emulation layer
    # see
    #   http://search.cpan.org/dist/Test-Simple/lib/Test/More.pm
    # for Perl's documentation - these functions should behave
    # in the same way
    require 'test-more.php';
    # plan() the number of tests
    plan(6);
    # call ok() for each test you plan
    ok ('foo' == 'foo', 'foo is equal to foo');
    ok ('foo' != 'foo', 'foo is not equal to foo');
    # ok() can be other things as well
    is ('bar', 'bar', 'bar is bar');
    is ('baz', 'bar', 'baz is baz');
    isnt ('bar', 'beer', 'bar is not beer');
    like ('bar', '/ar$/', 'bar matches ar$');
    diag(&quot;printing some debugging information&quot;);
    # whoops! one too many tests.  I wonder what will happen...
    is ('biff', 'biff', 'baz is a baz');
  ?&gt;
</pre>
<p>the include library &quot;test-more.php&quot; is automatically generated by &quot;Apache::TestConfigPHP&quot; and configurations tweaked in such a a way that your PHP scripts can find it without issue. the functions provided by &quot;test-more.php&quot; are equivalent in name and function to those in &quot;Test::More&quot;, a standard Perl testing library, so you can see that manpage for details on the syntax and functionality of each.</p>
<p>at this point, we have enough in place to run some tests from PHP-land - a &quot;Makefile.PL&quot; to configure Apache for us, and a PHP script in &quot;t/response/TestFoo/bar.php&quot; to send some results out to the testing engine. issuing &quot;make test&quot; would start Apache, issue the request to &quot;bar.php&quot;, generate a report, and shut down Apache. the report would look like something like this after running the tests in verbose mode (eg &quot;make test TEST_VERBOSE=1&quot;):</p>

<pre>  t/php/bar....1..6
  ok 1 - foo is equal to foo
  not ok 2 - foo is not equal to foo
  #     Failed test (/src/devel/perl-php-test/t/response/TestFoo/bar.php at line 13)
  ok 3 - bar is bar
  not ok 4 - baz is baz
  #     Failed test (/src/devel/perl-php-test/t/response/TestFoo/bar.php at line 17)
  #           got: 'baz'
  #      expected: 'bar'
  ok 5 - bar is not beer
  ok 6 - bar matches ar$
  # printing some debugging information
  ok 7 - baz is a baz
  FAILED tests 2, 4, 7
          Failed 3/6 tests, 50.00% okay
  Failed Test Stat Wstat Total Fail  Failed  List of Failed
  -------------------------------------------------------------------------------
  t/php/bar.t                6    3  50.00%  2 4 7
  Failed 1/1 test scripts, 0.00% okay. 1/6 subtests failed, 83.33% okay.
</pre>
<p>note that the actual test file that was run was &quot;t/php/bar.t&quot;. this file is autogenerated based on the &quot;t/response/TestFoo/bar.php&quot; pattern of your PHP script. &quot;t/php/bar.t&quot; happens to be written in Perl, but you really don't need to worry about it too much.</p>
<p>as an interesting aside, if you are using perl-5.8.3 or later you can actually create your own &quot;t/foo.php&quot; client-side scripts and they will be run via php (using our &quot;php.ini&quot;). but more on that later...</p> <h2>SEE ALSO</h2>
<p>the best source of information about using Apache-Test with PHP (at this time) is probably the talk given at ApacheCon 2004 (&lt;http://xrl.us/phpperl&gt;), as well as the code from the talk (&lt;http://xrl.us/phpperlcode&gt;). there is also the online tutorial &lt;http://perl.apache.org/docs/general/testing/testing.html&gt; which has all of the mod_perl-specific syntax and features have been ported to PHP with this class.</p> <h2>AUTHOR</h2>
<p>&quot;Apache-Test&quot; is a community effort, maintained by a group of dedicated volunteers.</p>
<p>Questions can be asked at the test-dev &lt;at&gt; httpd.apache.org list For more information see: http://httpd.apache.org/test/.</p>
