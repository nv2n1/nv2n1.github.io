---
title: "App::Stacktrace(3)"
name: "app-stacktrace"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-stacktrace/"
description: "App::Stacktrace – Stack trace"
---

<p>App::Stacktrace – Stack trace</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>SYNOPSIS</h2>
<pre><code>  perl-stacktrace [option] pid
    -m      Prints a gdb script
    -v      Verbose debugging
    -c      Additionally, prints C stacktrace
    --help  Show this help
    --exec  exec() into gdb</code></pre><h2>DESCRIPTION</h2>
<p>perl-stacktrace prints Perl stack traces of Perl threads for a given Perl process. For each Perl frame, the full file name and line number are printed.</p>
<p>For example, a stack dump of a running perl program:</p>

<pre>    $ ps x | grep cpan
    24077 pts/12   T      0:01 /usr/local/bin/perl /usr/local/bin/cpan
    24093 pts/12   S+     0:00 grep cpan
    $ perl-stacktrace 24077
    0x00d73416 in __kernel_vsyscall ()
    /usr/local/bin/cpan:11
    /usr/local/lib/perl5/5.12.2/App/Cpan.pm:364
    /usr/local/lib/perl5/5.12.2/App/Cpan.pm:295
    /usr/local/lib/perl5/5.12.2/CPAN.pm:339
    /usr/local/lib/perl5/5.12.2/Term/ReadLine.pm:198
</pre> <h2>API</h2>
<p>There exists an internal API</p> <h3>new</h3>
<p>This accepts the following parameters by applying them through Getopt::Long. This is actually just a front for the script <i>perl-stacktrace</i>'s command line handling.</p>

<pre>  App::Stacktrace-&gt;new(
      $pid,       # The process to attach to
      'm',        # Dump the generated script
      'v',        # Verbose
      'exec',     # exec() into gdb
      '--noexec', # system() into gdb
  );
</pre> <h3>run</h3>
<p>Runs the app program as configured by the &quot;-&gt;new(...)&quot; method.</p>

<pre>    $obj = App::Stacktrace-&gt;new( ... );
    $obj-&gt;run;
</pre>
