---
title: "Test::Fork(3)"
name: "test-fork"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-fork/"
description: "Test::Fork – test code which forks"
---

<p>Test::Fork – test code which forks</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::More tests =&gt; 4;
    use Test::Fork;
    
    fork_ok(2, sub{
        pass("Test in the child process");
        pass("Another test in the child process");
    });
    
    pass("Test in the parent");</code></pre><h2>DESCRIPTION</h2>
<p><b>THIS IS ALPHA CODE!</b> The implementation is unreliable and the interface is subject to change.</p>
<p>Because each test has a number associated with it, testing code which forks is problematic. Coordinating the test number amongst the parent and child processes is complicated. Test::Fork provides a function to smooth over the complications.</p> <h3>Functions</h3>
<p>Each function is exported by default.</p>
<p><i></i><b><i>fork_ok</i></b><i></i></p>

<pre>    my $child_pid = fork_ok( $num_tests, sub {
        ...child test code...
    });
</pre>
<p>Runs the given child test code in a forked process. Returns the pid of the forked child process, or false if the fork fails.</p>
<p>$num_tests is the number of tests in your child test code. Consider it to be a sub-plan.</p>
<p><b>fork_ok()</b> itself is a test, if the fork fails it will fail. <b>fork_ok()</b> test does not count towards your $num_tests.</p>

<pre>    # This is three tests.
    fork_ok( 2, sub {
        is $foo, $bar;
        ok Something-&gt;method;
    });
</pre>
<p>The children are automatically reaped.</p> <h2>CAVEATS</h2>
<p>The failure of tests in a child process cannot be detected by the parent. Therefore, the normal end-of-test reporting done by Test::Builder will not notice failed child tests.</p>
<p>Test::Fork turns off test numbering in order to avoid test counter coordination issues. It turns it back on once the children are done running.</p>
<p>Test::Fork will wait for all your child processes to complete at the end of the parent process.</p> <h2>SEE ALSO</h2>
<p>Test::MultiFork</p> <h2>AUTHOR</h2>
<p>Michael G Schwern &lt;schwern@pobox.com&gt;</p> <h2>BUGS and FEEDBACK</h2>
<p>Please send all bugs and feature requests to <i>bug-Test-Fork</i> at <i>rt.cpan.org</i> or use the web interface via &lt;http://rt.cpan.org&gt;.</p>
<p>If you use it, please send feedback. I like getting feedback.</p> <h2>COPYRIGHT and LICENSE</h2>
<p>Copyright 2007-2008 by Michael G Schwern &lt;schwern@pobox.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://www.perl.com/perl/misc/Artistic.html</i></p>
