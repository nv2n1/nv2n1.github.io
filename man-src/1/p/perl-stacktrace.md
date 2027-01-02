---
title: "perl-stacktrace(1)"
name: "perl-stacktrace"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl-stacktrace/"
description: "perl-stacktrace – Stack trace"
---

<p>perl-stacktrace – Stack trace</p> <h2>VERSION</h2>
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
</pre>
