---
title: "Apache::TestRunPerl(3)"
name: "apache-testrunperl"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-testrunperl/"
description: "Apache::TestRunPerl – Run mod_perl-requiring Test Suite"
---

<p>Apache::TestRunPerl – Run mod_perl-requiring Test Suite</p> <h2>SYNOPSIS</h2>
<pre><code>  use Apache::TestRunPerl;
  Apache::TestRunPerl-&gt;new-&gt;run(@ARGV);</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Apache::TestRunPerl&quot; package controls the configuration and running of the test suite. It's a subclass of &quot;Apache::TestRun&quot;, and should be used only when you need to run mod_perl tests.</p>
<p>Refer to the &quot;Apache::TestRun&quot; manpage for information on the available API.</p>
