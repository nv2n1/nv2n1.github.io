---
title: "CGI::Session::Test::Default(3)"
name: "cgi-session-test-default"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-session-test-default/"
description: "CGI::Session::Test::Default – Run a suite of tests for a given CGI::Session::Driver"
---

<p>CGI::Session::Test::Default – Run a suite of tests for a given CGI::Session::Driver</p> <h3><b>new()</b></h3>
<pre>    my $t = CGI::Session::Test::Default-&gt;new(
        # These are all optional, with default as follows
        dsn   =&gt; &quot;driver:file&quot;,
        args  =&gt; undef,
        tests =&gt; 77,
    );
</pre>
<p>Create a new test object, possibly overriding some defaults.</p> <h3><b>number_of_tests()</b></h3>
<pre>    my $new_num = $t-&gt;number_of_tests($new_num);
</pre>
<p>A setter/accessor method to affect the number of tests to run, after new() has been called and before run().</p> <h3><b>run()</b></h3>
<pre>    $t-&gt;run();
</pre>
<p>Run the test suite. See new() for setting related options.</p>
