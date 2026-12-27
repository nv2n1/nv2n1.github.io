---
title: "Test2::Require::Fork(3)"
name: "test2-require-fork"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-require-fork/"
description: "Test2::Require::Fork – Skip a test file unless the system supports forking"
---

<p>Test2::Require::Fork – Skip a test file unless the system supports forking</p> <h2>DESCRIPTION</h2>
<p>It is fairly common to write tests that need to fork. Not all systems support forking. This library does the hard work of checking if forking is supported on the current system. If forking is not supported then this will skip all tests and exit true.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Require::Fork;
    ... Code that forks ...</code></pre><h2>EXPLANATION</h2>
<p>Checking if the current system supports forking is not simple. Here is an example of how to do it:</p>

<pre>    use Config;
    sub CAN_FORK {
        return 1 if $Config{d_fork};
        # Some platforms use ithreads to mimic forking
        return 0 unless $^O eq 'MSWin32' || $^O eq 'NetWare';
        return 0 unless $Config{useithreads};
        return 0 unless $Config{ccflags} =~ /-DPERL_IMPLICIT_SYS/;
        # Threads are not reliable before 5.008001
        return 0 unless $] &gt;= 5.008001;
        # Devel::Cover currently breaks with threads
        return 0 if $INC{'Devel/Cover.pm'};
        return 1;
    }
</pre>
<p>Duplicating this non-trivial code in all tests that need to fork is error-prone. It is easy to forget bits, or get it wrong. On top of these checks, you also need to tell the harness that no tests should run and why.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Test2::Require::RealFork</dt> 
<dd>Similar to this module, but will skip on any perl that only has fork emulation.</dd> 
<dt>Test2::Require::Threads</dt> 
<dd>Skip the test file if the system does not support threads.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Suite can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
