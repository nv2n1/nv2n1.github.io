---
title: "Test2::Tools::Subtest(3)"
name: "test2-tools-subtest"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-tools-subtest/"
description: "Test2::Tools::Subtest – Tools for writing subtests"
---

<p>Test2::Tools::Subtest – Tools for writing subtests</p> <h2>DESCRIPTION</h2>
<p>This package exports subs that let you write subtests.</p>
<p>There are two types of subtests, buffered and streamed. Streamed subtests mimic subtests from Test::More in that they render all events as soon as they are produced. Buffered subtests wait until the subtest completes before rendering any results.</p>
<p>The main difference is that streamed subtests are unreadable when combined with concurrency. Buffered subtests look fine with any number of concurrent threads and processes.</p> <h2>SYNOPSIS</h2>
<h3>BUFFERED</h3><pre><code>    use Test2::Tools::Subtest qw/subtest_buffered/;
    subtest_buffered my_test =&gt; sub {
        ok(1, "subtest event A");
        ok(1, "subtest event B");
    };</code></pre><p>This will produce output like this:</p><pre><code>    ok 1 - my_test {
        ok 1 - subtest event A
        ok 2 - subtest event B
        1..2
    }</code></pre><h3>STREAMED</h3><p>The default option is 'buffered'. If you want streamed subtests, the way Test::Builder does it, use this:</p><pre><code>    use Test2::Tools::Subtest qw/subtest_streamed/;
    subtest_streamed my_test =&gt; sub {
        ok(1, "subtest event A");
        ok(1, "subtest event B");
    };</code></pre><p>This will produce output like this:</p><pre><code>    # Subtest: my_test
        ok 1 - subtest event A
        ok 2 - subtest event B
        1..2
    ok 1 - Subtest: my_test</code></pre><h2>IMPORTANT NOTE</h2>
<p>You can use &quot;bail_out&quot; or &quot;skip_all&quot; in a subtest, but not in a BEGIN block or &quot;use&quot; statement. This is due to the way flow control works within a BEGIN block. This is not normally an issue, but can happen in rare conditions using eval, or script files as subtests.</p> <h2>EXPORTS</h2>
<dl> 
<dt>subtest_streamed $name =&gt; $sub</dt> 
 
<dt>subtest_streamed($name, $sub, @args)</dt> 
 
<dt>subtest_streamed $name =&gt; \%params, $sub</dt> 
 
<dt>subtest_streamed($name, \%params, $sub, @args)</dt> 
<dd>Run subtest coderef, stream events as they happen. <p>&quot;\%params&quot; is a hashref with any arguments you wish to pass into hub construction.</p> </dd> 
<dt>subtest_buffered $name =&gt; $sub</dt> 
 
<dt>subtest_buffered($name, $sub, @args)</dt> 
 
<dt>subtest_buffered $name =&gt; \%params, $sub</dt> 
 
<dt>subtest_buffered($name, \%params, $sub, @args)</dt> 
<dd>Run subtest coderef, render events all at once when subtest is complete. <p>&quot;\%params&quot; is a hashref with any arguments you wish to pass into hub construction.</p> </dd>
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
