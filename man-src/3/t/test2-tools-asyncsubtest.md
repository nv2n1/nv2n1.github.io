---
title: "Test2::Tools::AsyncSubtest(3)"
name: "test2-tools-asyncsubtest"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-tools-asyncsubtest/"
description: "Test2::Tools::AsyncSubtest – Tools for writing async subtests."
---

<p>Test2::Tools::AsyncSubtest – Tools for writing async subtests.</p> <h2>DESCRIPTION</h2>
<p>These are tools for writing async subtests. Async subtests are subtests which can be started and stashed so that they can continue to receive events while other events are also being generated.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Bundle::Extended;
    use Test2::Tools::AsyncSubtest;
    my $ast1 = async_subtest local =&gt; sub {
        ok(1, "Inside subtest");
    };
    my $ast2 = fork_subtest child =&gt; sub {
        ok(1, "Inside subtest in another process");
    };
    # You must call finish on the subtests you create. Finish will wait/join on
    # any child processes and threads.
    $ast1-&gt;finish;
    $ast2-&gt;finish;
    done_testing;</code></pre><h2>EXPORTS</h2>
<p>Everything is exported by default.</p>
<dl> 
<dt>$ast = async_subtest $name</dt> 
 
<dt>$ast = async_subtest $name =&gt; sub { ... }</dt> 
 
<dt>$ast = async_subtest $name =&gt; \%hub_params, sub { ... }</dt> 
<dd>Create an async subtest. Run the codeblock if it is provided.</dd> 
<dt>$ast = fork_subtest $name =&gt; sub { ... }</dt> 
 
<dt>$ast = fork_subtest $name =&gt; \%hub_params, sub { ... }</dt> 
<dd>Create an async subtest. Run the codeblock in a forked process.</dd> 
<dt>$ast = thread_subtest $name =&gt; sub { ... }</dt> 
 
<dt>$ast = thread_subtest $name =&gt; \%hub_params, sub { ... }</dt> 
<dd><b>** DISCOURAGED **</b> Threads are fragile. Thread tests are not even run unless the AUTHOR_TESTING or T2_DO_THREAD_TESTS env vars are enabled. <p>Create an async subtest. Run the codeblock in a thread.</p> </dd>
</dl> <h2>NOTES</h2>
<dl> 
<dt>Async Subtests are always buffered.</dt> 
<dd>Always buffered.</dd> 
<dt>Do not use <b>done_testing()</b> yourself.</dt> 
<dd>using <b>done_testing()</b> inside an async subtest will not work properly, the async subtest must be finalized by calling &quot;$st-&gt;finish&quot;.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-AsyncSubtest can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
