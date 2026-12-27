---
title: "Test::use::ok(3)"
name: "test-use-ok"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-use-ok/"
description: "Test::use::ok – Alternative to Test::More::use_ok"
---

<p>Test::use::ok – Alternative to Test::More::use_ok</p> <h2>SYNOPSIS</h2>
<pre><code>    use ok 'Some::Module';</code></pre><h2>DESCRIPTION</h2>
<p>According to the <b>Test::More</b> documentation, it is recommended to run use_ok() inside a &quot;BEGIN&quot; block, so functions are exported at compile-time and prototypes are properly honored.</p>
<p>That is, instead of writing this:</p>

<pre>    use_ok( 'Some::Module' );
    use_ok( 'Other::Module' );
</pre>
<p>One should write this:</p>

<pre>    BEGIN { use_ok( 'Some::Module' ); }
    BEGIN { use_ok( 'Other::Module' ); }
</pre>
<p>However, people often either forget to add &quot;BEGIN&quot;, or mistakenly group &quot;use_ok&quot; with other tests in a single &quot;BEGIN&quot; block, which can create subtle differences in execution order.</p>
<p>With this module, simply change all &quot;use_ok&quot; in test scripts to &quot;use ok&quot;, and they will be executed at &quot;BEGIN&quot; time. The explicit space after &quot;use&quot; makes it clear that this is a single compile-time action.</p> <h2>SEE ALSO</h2>
<p>Test::More</p> <h2>MAINTAINER</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>CC0 1.0 Universal</h2>
<p>To the extent possible under law, 唐鳳 has waived all copyright and related or neighboring rights to Test::use::ok.</p>
<p>This work is published from Taiwan.</p>
<p>&lt;https://creativecommons.org/publicdomain/zero/1.0/&gt;</p>
