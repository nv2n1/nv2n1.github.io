---
title: "Test::FITesque(3)"
name: "test-fitesque"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-fitesque/"
description: "Test::FITesque – the FITesque framework!"
---

<p>Test::FITesque – the FITesque framework!</p> <h2>VERSION</h2>
<p>Version 0.04</p> <h2>DESCRIPTION</h2>
<p>Test::FITesque is a framework designed to emulate the FIT &lt;http://fit.c2.com&gt; framework, but with a more perlish touch. While it is possible to use the FIT framework from within perl, it has a lot of unnecessary overhead related to its origins in the Java world.</p>
<p>I created Test::FITesque for the following reasons:</p>
<ul> <li>I wanted to store my fixture tables in whatever format i wanted (JSON, YAML, Storable, etc)</li> <li>I wanted to simplify the execution process to make it very transparent. I have used FitNesse up to this point along with the perl server, but found that the java framework was painful to debug and overly complex for the task it needed to achieve.</li> <li>I wanted to use the normal perl testing tools and utilities to fit my workflow more closely.</li> <li>I also wanted to be able to save the TAP output to more easily capture test results over time to track regressions and problematic tests.</li>
</ul> <h2>INTRODUCTION</h2>
<p>FITesque starts with creating FITesque fixtures which are simply packages which allow for the creation of objects upon which methods can be called.</p>

<pre>  package MyApp::Test::Fixture;
  use strict;
  use warnings;
  use base qw(Test::FITesque::Fixture);
  use Test::More;
  file_exists : Test {
    my ($self, $file) = @_;
    ok -e $file, qq{File '$file' exists};
  }
</pre>
<p>This simple fixture can now be run with a very basic and simple test.</p>

<pre>  my $test = Test::FITesque::Test-&gt;new({
    data =&gt; [
      ['MyApp::Test::Fixture'],
      ['file_exists', '/etc/hosts']
    ]  
  });
  $test-&gt;run_tests();
</pre>
<p>The data option is simply a table of data to use when executing the fixture test. The first row must refer to the name of the Test::FITesque::Fixture based fixture you wish to execute (like MyApp::Test::Fixture above). Any other cells in this row will be passed to the <b>new()</b> method on the Fixture class.</p>
<p>The following rows are all method calls on an instance of the Fixture class. This first cell must refer to a method name in the Fixture class, all following cells will be passed to the methods as arguments.</p>
<p>The <b>run_tests()</b> method on the FITesque test will simply run these methods in the order specified while taking care of maintaining TAP test count and the like underneath.</p>
<p>If you have more than one instance of a test to run, you can add it to a suite.</p>

<pre>  my $suite = Test::FITesque::Suite-&gt;new({
    data =&gt; [$test1, $test2, $test3]  
  });
  $suite-&gt;run_tests();
</pre>
<p>This will also allow you to run test fixtures in a more dynamic fashion while still taking care of TAP test count.</p>
<p>Suites can not only take a list of tests to run, but also suites themselves.</p>
<p>The Test::FITesque package also supplies some handy helper functions to wrap most of the logic up for you. Please see the SYNOPSIS below for more information.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::FITesque;
  run_tests {
    suite { ... },
    test { 
      ['MyApp::Test::Fixture'],
      ['file_exists', '/etc/hosts']
    }
  };</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>test</h3>
<pre>  test {
    ['Fixture::Class'],
    ['divides',    qw(8 4 2)],
    ['multiplies', qw(5 6 30)],
    ['adds',       qw(4 3 7)],
  }
</pre>
<p>This function will return a Test::FITesque::Test object. It takes a coderef which returns a list of array references of which the first must refer to your FITesque fixture.</p> <h3>suite</h3>
<pre>  suite {
    test {
      ...  
    },
    test {
      ...
    },
    suite {
      test {
        ...
      }
    },
  }
</pre>
<p>This function will return a Test::FITesque::Suite object. It takes a coderef which returns a list of Test::FITesque::Test objects or/and Test::FITesque::Suite objects.</p> <h3>run_tests</h3>
<pre>  run_tests {
    suite {
      ...
    },
    test {
      ...
    }
  }
</pre>
<p>This function takes a coderef of suite and/or test objects. This will then wrap these all into a suite and call Test::FITesque::Suite's run_tests method.</p> <h2>SEE ALSO</h2>
<p>Test::FITesque::Fixture, Test::FITesque::Test, Test::FITesque::Suite</p> <h2>TEST COVERAGE</h2>
<p>This distribution is heavily unit and system tested for compatibility with Test::Builder. If you come across any bugs, please send me or submit failing tests to Test-FITesques RT queue. Please see the 'SUPPORT' section below on how to supply these.</p>

<pre> ---------------------------- ------ ------ ------ ------ ------ ------ ------
 File                           stmt   bran   cond    sub    pod   time  total
 ---------------------------- ------ ------ ------ ------ ------ ------ ------
 blib/lib/Test/FITesque.pm     100.0  100.0    n/a  100.0  100.0    5.2  100.0
 .../Test/FITesque/Fixture.pm  100.0  100.0  100.0  100.0  100.0   29.1  100.0
 ...ib/Test/FITesque/Suite.pm  100.0  100.0  100.0  100.0  100.0   14.6  100.0
 ...lib/Test/FITesque/Test.pm  100.0  100.0  100.0  100.0  100.0   51.1  100.0
 Total                         100.0  100.0  100.0  100.0  100.0  100.0  100.0
 ---------------------------- ------ ------ ------ ------ ------ ------ ------
</pre> <h2>AUTHOR</h2>
<p>Scott McWhirter, &quot;&lt;konobi at cpan.org&gt;&quot;</p> <h2>TODO</h2>
<ul> <li>Add more documentation</li> <li>Add some cookbook examples</li> <li>Look at some of the Fixture base class code to see if it can be restructured to allow for more evil coderef support.</li> <li>Update code to take advantage of newer Test::Harness/Test::Builder features.</li>
</ul> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-test-fitesque at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-FITesque&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>LIMITATIONS</h2>
<p>Due to limitations in the TAP protocol and perl's TAP tools such as Test::Harness, all Fixture tables have to be held in memory. It also means that Fixture tables cannot be treated as a stream so there is no easy way to separate out which tables output is which. To remedy this, I suggest that you pass a 'name' parameter to the Fixture classes constructor and print this to screen or use the <b>diag()</b> function from Test::More.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Test::FITesque
</pre>
<p>You can also look for information at:</p>
<ul> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Test-FITesque&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Test-FITesque&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Test-FITesque&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Test-FITesque&gt;</p> </li>
</ul> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007 Scott McWhirter, all rights reserved.</p>
<p>This program is released under the following license: BSD. Please see the LICENSE file included in this distribution for details.</p>
