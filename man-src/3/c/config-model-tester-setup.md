---
title: "Config::Model::Tester::Setup(3)"
name: "config-model-tester-setup"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-tester-setup/"
description: "Config::Model::Tester::Setup – Common test setup functions for Config::Model"
---

<p>Config::Model::Tester::Setup – Common test setup functions for Config::Model</p> <h2>VERSION</h2>
<p>version 4.010</p> <h2>SYNOPSIS</h2>
<pre><code> # in t/some_test.t
 use warnings;
 use strict;
 use Config::Model::Tester::Setup qw/init_test setup_test_dir/;
 my ($model, $trace) = init_test();
 # pseudo root where config files are written by config-model as setup
 # by init_test
 my $wr_root = setup_test_dir();</code></pre><h2>DESCRIPTION</h2>
<p>This module provide 2 functions to setup a test environment that can be used in most test involving Config::Model.</p> <h2>FUNCTIONS</h2> <h3>init_test</h3>
<p>Scan test command line options and initialise a Config::Model object.</p>
<p>Returns a list containing a Config::Model object, a boolean and a hash. The boolean is true if option &quot;--trace&quot; was used on the command line.</p>
<p>Default command options are:</p>
<ul> <li>&quot;--error&quot;: When set, error handled by Config::Model::Exception shows a strack trace when dying.</li> <li>&quot;--log&quot;: When set, Log::Log4perl uses the config from file &quot;~/.log4config-model&quot; or the default config provided by Config::Model. By default, only Error level and above are shown. Note that log tests are disabled when this option is set, so you may see a lot of harmless Warning messages during tests (which depend on the tests to be run). Experimental.</li> <li>&quot;--trace&quot;: the value of this option is given back to the caller of &quot;init_test&quot;. Usually, this value is used to show more information regarding the tests being run.</li>
</ul>
<p>More options can be passed to &quot;init_test&quot; using option definitions like the one defined in Getopt::Long . The value of the command line options are returned in the 3rd returned value.</p>
<p>For instance, for a test named &quot;t/my_test.t&quot; calling :</p>

<pre>  init_test('foo', 'bar=s')
</pre>
<p>The test file can be run with:</p>

<pre>  perl t/my_test.t --foo --bar=baz --log --trace
</pre>
<p>&quot;init_test&quot; returns:</p>

<pre>  ($model, 1, { foo =&gt; 1, bar =&gt; 'baz', log =&gt; 1 , trace =&gt; 1, error =&gt; 0 })
</pre> <h3>setup_test_dir</h3>
<p>Cleanup and create a test directory in &quot;wr_root/test-script-name&quot;. For instance this function creates directory &quot;wr_root/foo&quot; for test &quot;t/foo.t&quot;</p>
<p>Returns a Path::Tiny object of the test directory.</p> <h2>SEE ALSO</h2>
<ul> <li>Config::Model</li> <li>Test::More</li>
</ul> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013-2020, 2026 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
