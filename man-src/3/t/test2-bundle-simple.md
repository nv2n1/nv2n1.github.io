---
title: "Test2::Bundle::Simple(3)"
name: "test2-bundle-simple"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-bundle-simple/"
description: "Test2::Bundle::Simple – ALMOST a drop-in replacement for Test::Simple."
---

<p>Test2::Bundle::Simple – ALMOST a drop-in replacement for Test::Simple.</p> <h2>DESCRIPTION</h2>
<p>This bundle is intended to be a (mostly) drop-in replacement for Test::Simple. See &quot;KEY DIFFERENCES FROM Test::Simple&quot; for details.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Bundle::Simple;
    ok(1, "pass");
    done_testing;</code></pre><h2>PLUGINS</h2>
<p>This loads Test2::Plugin::ExitSummary.</p> <h2>TOOLS</h2>
<p>These are all from Test2::Tools::Basic.</p>
<dl> 
<dt>ok($bool, $name)</dt> 
<dd>Run a test. If bool is true, the test passes. If bool is false, it fails.</dd> 
<dt>plan($count)</dt> 
<dd>Tell the system how many tests to expect.</dd> 
<dt>skip_all($reason)</dt> 
<dd>Tell the system to skip all the tests (this will exit the script).</dd> 
<dt><b>done_testing()</b>;</dt> 
<dd>Tell the system that all tests are complete. You can use this instead of setting a plan.</dd>
</dl> <h2>KEY DIFFERENCES FROM Test::Simple</h2>
<dl> 
<dt>You cannot plan at import.</dt> 
<dd>THIS WILL <b>NOT</b> WORK:  <pre>    use Test2::Bundle::Simple tests =&gt; 5;
    </pre> <p>Instead you must plan in a separate statement:</p>  <pre>    use Test2::Bundle::Simple;
    plan 5;
    </pre> </dd> 
<dt>You have three subs imported for use in planning</dt> 
<dd>Use plan($count), skip_all($reason), or done_testing() for your planning.</dd>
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
