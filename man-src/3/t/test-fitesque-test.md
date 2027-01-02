---
title: "Test::FITesque::Test(3)"
name: "test-fitesque-test"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-fitesque-test/"
description: "Test::FITesque::Test – A FITesque test"
---

<p>Test::FITesque::Test – A FITesque test</p> <h2>SYNOPSIS</h2>
<pre><code>  my $test = Test::FITesque::Test-&gt;new();
  # add test rows
  $test-&gt;add( ... );
  $test-&gt;add( ... );
  # return number of TAP tests
  $test-&gt;test_count();
  $test-&gt;run_tests();</code></pre> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $test = Test::FITesque::Test-&gt;new();
</pre>
<p>This is a simple constructor. It takes a hashref of options:</p>
<dl> 
<dt>data</dt> 
<dd>This is an arrayref of arrayrefs for the FITesque run.</dd>
</dl>
<p>Please note that the first test row that is added must be the FITesque fixture class name, followed by the arguments to be passed to its constructor.</p> <h3>add</h3>
<pre>  $test-&gt;add(qw(Foo::Fixture some constructor args));
  $test-&gt;add('click button', 'search');
</pre>
<p>This method allows you to add FITesque test rows individually. As with the data option in the constructor, the first row added must be the Fixture class name and its constructor arguments.</p> <h3>test_count</h3>
<pre>  my $count = $test-&gt;test_count();
</pre>
<p>This method returns the number of TAP tests expected to be run during the test run.</p> <h3>run_tests</h3>
<pre>  $test-&gt;run_tests();
</pre>
<p>This method will run the FITesque test based upon the data supplied.</p> <h2>AUTHOR</h2>
<p>Scott McWhirter, &quot;&lt;konobi@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007 Scott McWhirter, all rights reserved.</p>
<p>This program is released under the following license: BSD. Please see the LICENSE file included in this distribution for details.</p>
