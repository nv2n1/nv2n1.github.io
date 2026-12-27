---
title: "Test2::Bundle::Extended(3)"
name: "test2-bundle-extended"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-bundle-extended/"
description: "Test2::Bundle::Extended – Old name for Test2::V0"
---

<p>Test2::Bundle::Extended – Old name for Test2::V0</p> <h2>*** DEPRECATED ***</h2>
<p>This bundle has been renamed to Test2::V0, in which the ':v1' tag has been removed as unnecessary.</p> <h2>DESCRIPTION</h2>
<p>This is the big-daddy bundle. This bundle includes nearly every tool, and several plugins, that the Test2 author uses. This bundle is used extensively to test Test2::Suite itself.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Bundle::Extended ':v1';
    ok(1, "pass");
    ...
    done_testing;</code></pre><h2>RESOLVING CONFLICTS WITH MOOSE</h2>
<pre>    use Test2::Bundle::Extended '!meta';
</pre>
<p>Moose and Test2::Bundle::Extended both export very different meta() subs. Adding '!meta' to the import args will prevent the sub from being imported. This bundle also exports the sub under the name meta_check() so you can use that spelling as an alternative.</p> <h3>TAGS</h3>
<dl> 
<dt>:v1</dt> 
 
<dt>:DEFAULT</dt> 
<dd>The following are all identical:  <pre>    use Test2::Bundle::Extended;
    use Test2::Bundle::Extended ':v1';
    use Test2::Bundle::Extended ':DEFAULT';
    </pre> </dd>
</dl> <h3>RENAMING ON IMPORT</h3>
<pre>    use Test2::Bundle::Extended ':v1', '!ok', ok =&gt; {-as =&gt; 'my_ok'};
</pre>
<p>This bundle uses Importer for exporting, as such you can use any arguments it accepts.</p>
<p>Explanation:</p>
<dl> 
<dt>':v1'</dt> 
<dd>Use the default tag, all default exports.</dd> 
<dt>'!ok'</dt> 
<dd>Do not export ok()</dd> 
<dt>ok =&gt; {-as =&gt; 'my_ok'}</dt> 
<dd>Actually, go ahead and import ok() but under the name my_ok().</dd>
</dl>
<p>If you did not add the '!ok' argument then you would have both ok() and my_ok()</p> <h2>PRAGMAS</h2>
<p>All of these can be disabled via individual import arguments, or by the &quot;-no_pragmas&quot; argument.</p>

<pre>    use Test2::Bundle::Extended -no_pragmas =&gt; 1;
</pre> <h3>STRICT</h3>
<p>strict is turned on for you. You can disable this with the &quot;-no_strict&quot; or &quot;-no_pragmas&quot; import arguments:</p>

<pre>    use Test2::Bundle::Extended -no_strict =&gt; 1;
</pre> <h3>WARNINGS</h3>
<p>warnings are turned on for you. You can disable this with the &quot;-no_warnings&quot; or &quot;-no_pragmas&quot; import arguments:</p>

<pre>    use Test2::Bundle::Extended -no_warnings =&gt; 1;
</pre> <h3>UTF8</h3>
<p>This is actually done via the Test2::Plugin::UTF8 plugin, see the &quot;PLUGINS&quot; section for details.</p>
<p><b>Note:</b> &quot;-no_pragmas =&gt; 1&quot; will turn off the entire plugin.</p> <h2>PLUGINS</h2> <h3>SRAND</h3>
<p>See Test2::Plugin::SRand.</p>
<p>This will set the random seed to today's date. You can provide an alternate seed with the &quot;-srand&quot; import option:</p>

<pre>    use Test2::Bundle::Extended -srand =&gt; 1234;
</pre> <h3>UTF8</h3>
<p>See Test2::Plugin::UTF8.</p>
<p>This will set the file, and all output handles (including formatter handles), to utf8. This will turn on the utf8 pragma for the current scope.</p>
<p>This can be disabled using the &quot;-no_utf8 =&gt; 1&quot; or &quot;-no_pragmas =&gt; 1&quot; import arguments.</p>

<pre>    use Test2::Bundle::Extended -no_utf8 =&gt; 1;
</pre> <h3>EXIT SUMMARY</h3>
<p>See Test2::Plugin::ExitSummary.</p>
<p>This plugin has no configuration.</p> <h2>API FUNCTIONS</h2>
<p>See Test2::API for these</p>
<dl> 
<dt>$ctx = <b>context()</b></dt> 
 
<dt>$events = intercept { ... }</dt> 

</dl> <h2>TOOLS</h2> <h3>TARGET</h3>
<p>See Test2::Tools::Target.</p>
<p>You can specify a target class with the &quot;-target&quot; import argument. If you do not provide a target then $CLASS and CLASS() will not be imported.</p>

<pre>    use Test2::Bundle::Extended -target =&gt; 'My::Class';
    print $CLASS;  # My::Class
    print CLASS(); # My::Class
</pre>
<p>Or you can specify names:</p>

<pre>    use Test2::Bundle::Extended -target =&gt; { pkg =&gt; 'Some::Package' };
    pkg()-&gt;xxx; # Call 'xxx' on Some::Package
    $pkg-&gt;xxx;  # Same
</pre>
<dl> 
<dt>$CLASS</dt> 
<dd>Package variable that contains the target class name.</dd> 
<dt>$class = <b>CLASS()</b></dt> 
<dd>Constant function that returns the target class name.</dd>
</dl> <h3>DEFER</h3>
<p>See Test2::Tools::Defer.</p>
<dl> 
<dt>def $func =&gt; @args;</dt> 
 
<dt><b>do_def()</b></dt> 

</dl> <h3>BASIC</h3>
<p>See Test2::Tools::Basic.</p>
<dl> 
<dt>ok($bool, $name)</dt> 
 
<dt>pass($name)</dt> 
 
<dt>fail($name)</dt> 
 
<dt>diag($message)</dt> 
 
<dt>note($message)</dt> 
 
<dt>$todo = todo($reason)</dt> 
 
<dt>todo $reason =&gt; sub { ... }</dt> 
 
<dt>skip($reason, $count)</dt> 
 
<dt>plan($count)</dt> 
 
<dt>skip_all($reason)</dt> 
 
<dt><b>done_testing()</b></dt> 
 
<dt>bail_out($reason)</dt> 

</dl> <h3>COMPARE</h3>
<p>See Test2::Tools::Compare.</p>
<dl> 
<dt>is($got, $want, $name)</dt> 
 
<dt>isnt($got, $do_not_want, $name)</dt> 
 
<dt>like($got, qr/match/, $name)</dt> 
 
<dt>unlike($got, qr/mismatch/, $name)</dt> 
 
<dt>$check = match(qr/pattern/)</dt> 
 
<dt>$check = mismatch(qr/pattern/)</dt> 
 
<dt>$check = validator(sub { return $bool })</dt> 
 
<dt>$check = hash { ... }</dt> 
 
<dt>$check = array { ... }</dt> 
 
<dt>$check = bag { ... }</dt> 
 
<dt>$check = object { ... }</dt> 
 
<dt>$check = meta { ... }</dt> 
 
<dt>$check = number($num)</dt> 
 
<dt>$check = string($str)</dt> 
 
<dt>$check = check_isa($class_name)</dt> 
 
<dt>$check = in_set(@things)</dt> 
 
<dt>$check = not_in_set(@things)</dt> 
 
<dt>$check = check_set(@things)</dt> 
 
<dt>$check = item($thing)</dt> 
 
<dt>$check = item($idx =&gt; $thing)</dt> 
 
<dt>$check = field($name =&gt; $val)</dt> 
 
<dt>$check = call($method =&gt; $expect)</dt> 
 
<dt>$check = call_list($method =&gt; $expect)</dt> 
 
<dt>$check = call_hash($method =&gt; $expect)</dt> 
 
<dt>$check = prop($name =&gt; $expect)</dt> 
 
<dt>$check = check($thing)</dt> 
 
<dt>$check = T()</dt> 
 
<dt>$check = F()</dt> 
 
<dt>$check = D()</dt> 
 
<dt>$check = <b>DF()</b></dt> 
 
<dt>$check = E()</dt> 
 
<dt>$check = <b>DNE()</b></dt> 
 
<dt>$check = <b>FDNE()</b></dt> 
 
<dt>$check = U()</dt> 
 
<dt>$check = L()</dt> 
 
<dt>$check = exact_ref($ref)</dt> 
 
<dt><b>end()</b></dt> 
 
<dt><b>etc()</b></dt> 
 
<dt>filter_items { grep { ... } @_ }</dt> 
 
<dt>$check = event $type =&gt; ...</dt> 
 
<dt>@checks = fail_events $type =&gt; ...</dt> 

</dl> <h3>CLASSIC COMPARE</h3>
<p>See Test2::Tools::ClassicCompare.</p>
<dl> 
<dt>cmp_ok($got, $op, $want, $name)</dt> 

</dl> <h3>SUBTEST</h3>
<p>See Test2::Tools::Subtest.</p>
<dl> 
<dt>subtest $name =&gt; sub { ... }</dt> 
<dd>(Note: This is called subtest_buffered() in the Tools module.)</dd>
</dl> <h3>CLASS</h3>
<p>See Test2::Tools::Class.</p>
<dl> 
<dt>can_ok($thing, @methods)</dt> 
 
<dt>isa_ok($thing, @classes)</dt> 
 
<dt>DOES_ok($thing, @roles)</dt> 

</dl> <h3>ENCODING</h3>
<p>See Test2::Tools::Encoding.</p>
<dl> 
<dt>set_encoding($encoding)</dt> 

</dl> <h3>EXPORTS</h3>
<p>See Test2::Tools::Exports.</p>
<dl> 
<dt>imported_ok('function', '$scalar', ...)</dt> 
 
<dt>not_imported_ok('function', '$scalar', ...)</dt> 

</dl> <h3>REF</h3>
<p>See Test2::Tools::Ref.</p>
<dl> 
<dt>ref_ok($ref, $type)</dt> 
 
<dt>ref_is($got, $want)</dt> 
 
<dt>ref_is_not($got, $do_not_want)</dt> 

</dl> <h3>MOCK</h3>
<p>See Test2::Tools::Mock.</p>
<dl> 
<dt>$control = mock ...</dt> 
 
<dt>$bool = mocked($thing)</dt> 

</dl> <h3>EXCEPTION</h3>
<p>See Test2::Tools::Exception.</p>
<dl> 
<dt>$exception = dies { ... }</dt> 
 
<dt>$bool = lives { ... }</dt> 
 
<dt>$bool = try_ok { ... }</dt> 

</dl> <h3>WARNINGS</h3>
<p>See Test2::Tools::Warnings.</p>
<dl> 
<dt>$count = warns { ... }</dt> 
 
<dt>$warning = warning { ... }</dt> 
 
<dt>$warnings_ref = warnings { ... }</dt> 
 
<dt>$bool = no_warnings { ... }</dt> 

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
