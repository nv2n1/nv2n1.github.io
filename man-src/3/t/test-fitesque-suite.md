---
title: "Test::FITesque::Suite(3)"
name: "test-fitesque-suite"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-fitesque-suite/"
description: "Test::FITesque::Suite – FITesque test suite runner"
---

<p>Test::FITesque::Suite – FITesque test suite runner</p> <h2>SYNOPSIS</h2>
<pre><code>  my $suite   = Test::FITesque::Suite-&gt;new();
  my $test    = Test::FITesque::Test-&gt;new();
  my $suite2  = Test::FITesque::Suite-&gt;new();
    ...
  $suite-&gt;add($test, $suite2, ...);
  my $test_count = $suite-&gt;test_count();
  $suite-&gt;run_tests();</code></pre><h2>DESCRIPTION</h2>
<p>This package provides a way of running a suite of tests. It also allowed you to run suites of suites in whatever hierarchy you see fit.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $suite = Test::FITesque::Suite-&gt;new();
</pre>
<p>This method is a simple constructor, but can take a single parameter within a hashref:</p>
<dl> 
<dt>data</dt> 
<dd>This takes a simple arrayref of tests or suites.</dd>
</dl> <h3>add</h3>
<pre>  $suite-&gt;add($test, $suite2, ...);
</pre>
<p>This method allows you to add tests or suites to the current suite object.</p> <h3>test_count</h3>
<pre>  my $count = $suite-&gt;test_count();
</pre>
<p>This method returns the test count for all tests within the suite.</p> <h3>run_tests</h3>
<pre>  $suite-&gt;run_tests();
</pre>
<p>This method will run all tests within a suite.</p> <h2>AUTHOR</h2>
<p>Scott McWhirter, &quot;&lt;konobi@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007 Scott McWhirter, all rights reserved.</p>
<p>This program is released under the following license: BSD. Please see the LICENSE file included in this distribution for details.</p>
