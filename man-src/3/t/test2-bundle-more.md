---
title: "Test2::Bundle::More(3)"
name: "test2-bundle-more"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-bundle-more/"
description: "Test2::Bundle::More – ALMOST a drop-in replacement for Test::More."
---

<p>Test2::Bundle::More – ALMOST a drop-in replacement for Test::More.</p> <h2>DESCRIPTION</h2>
<p>This bundle is intended to be a (mostly) drop-in replacement for Test::More. See &quot;KEY DIFFERENCES FROM Test::More&quot; for details.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Bundle::More;
    ok(1, "pass");
    ...
    done_testing;</code></pre><h2>PLUGINS</h2>
<p>This loads Test2::Plugin::ExitSummary.</p> <h2>TOOLS</h2>
<p>These are from Test2::Tools::Basic. See Test2::Tools::Basic for details.</p>
<dl> 
<dt>ok($bool, $name)</dt> 
 
<dt>pass($name)</dt> 
 
<dt>fail($name)</dt> 
 
<dt>skip($why, $count)</dt> 
 
<dt>$todo = todo($why)</dt> 
 
<dt>diag($message)</dt> 
 
<dt>note($message)</dt> 
 
<dt>plan($count)</dt> 
 
<dt>skip_all($why)</dt> 
 
<dt><b>done_testing()</b></dt> 
 
<dt>BAIL_OUT($why)</dt> 

</dl>
<p>These are from Test2::Tools::ClassicCompare. See Test2::Tools::ClassicCompare for details.</p>
<dl> 
<dt>is($got, $want, $name)</dt> 
 
<dt>isnt($got, $donotwant, $name)</dt> 
 
<dt>like($got, qr/match/, $name)</dt> 
 
<dt>unlike($got, qr/mismatch/, $name)</dt> 
 
<dt>is_deeply($got, $want, &quot;Deep compare&quot;)</dt> 
 
<dt>cmp_ok($got, $op, $want, $name)</dt> 

</dl>
<p>These are from Test2::Tools::Class. See Test2::Tools::Class for details.</p>
<dl> 
<dt>isa_ok($thing, @classes)</dt> 
 
<dt>can_ok($thing, @subs)</dt> 

</dl>
<p>This is from Test2::Tools::Subtest. It is called subtest_streamed() in that package.</p>
<dl> 
<dt>subtest $name =&gt; sub { ... }</dt> 

</dl> <h2>KEY DIFFERENCES FROM Test::More</h2>
<dl> 
<dt>You cannot plan at import.</dt> 
<dd>THIS WILL <b>NOT</b> WORK:  <pre>    use Test2::Bundle::More tests =&gt; 5;
    </pre> <p>Instead you must plan in a separate statement:</p>  <pre>    use Test2::Bundle::More;
    plan 5;
    </pre> </dd> 
<dt>You have three subs imported for use in planning</dt> 
<dd>Use plan($count), skip_all($reason), or done_testing() for your planning.</dd> 
<dt>isa_ok accepts different arguments</dt> 
<dd>&quot;isa_ok&quot; in Test::More was:  <pre>    isa_ok($thing, $isa, $alt_thing_name);
    </pre> <p>This was very inconsistent with tools like &quot;can_ok($thing, @subs)&quot;.</p> <p>In Test2::Bundle::More, isa_ok() takes a $thing and a list of @isa.</p>  <pre>    isa_ok($thing, $class1, $class2, ...);
    </pre> </dd>
</dl> <h3>THESE FUNCTIONS AND VARIABLES HAVE BEEN REMOVED</h3>
<dl> 
<dt>$TODO</dt> 
<dd>See todo().</dd> 
<dt><b>use_ok()</b></dt> 
 
<dt><b>require_ok()</b></dt> 
<dd>These are not necessary. Use &quot;use&quot; and &quot;require&quot; directly. If there is an error loading the module the test will catch the error and fail.</dd> 
<dt><b>todo_skip()</b></dt> 
<dd>Not necessary.</dd> 
<dt><b>eq_array()</b></dt> 
 
<dt><b>eq_hash()</b></dt> 
 
<dt><b>eq_set()</b></dt> 
<dd>Discouraged in Test::More.</dd> 
<dt><b>explain()</b></dt> 
<dd>This started a fight between Test developers, who may now each write their own implementations in Test2. (See explain in Test::Most vs Test::More. Hint: Test::Most wrote it first, then Test::More added it, but broke compatibility).</dd> 
<dt><b>new_ok()</b></dt> 
<dd>Not necessary.</dd>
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
