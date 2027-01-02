---
title: "Test2::V1(3)"
name: "test2-v1"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-v1/"
description: "Test2::V1 – V1 edition of the Test2 recommended bundle."
---

<p>Test2::V1 – V1 edition of the Test2 recommended bundle.</p> <h2>DESCRIPTION</h2>
<p>This is the first sequel to Test2::V0. This module is recommended over Test2::V0 for new tests.</p> <h3>Key differences from Test2::V0</h3>
<dl> 
<dt>Only 1 export by default: <b>T2()</b></dt> 
 
<dt>No pragmas by default</dt> 
 
<dt>srand and utf8 are not enabled by default</dt> 
 
<dt>Easy to still import everything</dt> 
 
<dt>East to still enable pragmas</dt> 

</dl> <h2>NAMING, USING, DEPENDING</h2>
<p>This bundle should not change in a <i>severely</i> incompatible way. Some minor breaking changes, specially bugfixes, may be allowed. If breaking changes are needed then a new &quot;Test2::V#&quot; module should be released instead.</p>
<p>Adding new optional exports, and new methods on the <b>T2()</b> handle are not considered breaking changes, and are allowed without bumping the V# number. Adding new plugin shortcuts is also allowed, but they cannot be added to the &quot;-P&quot; or &quot;-plugins&quot; shortcuts without a bump in V# number.</p>
<p>As new &quot;V#&quot; modules are released old ones <i>may</i> be moved to different cpan distributions. You should always use a specific bundle version and list that version in your distributions testing requirements. You should never simply list Test2::Suite as your modules dep, instead list the specific bundle, or tools and plugins you use directly in your metadata.</p>
<p>See the &quot;JUSTIFICATION&quot; section for an explanation of why Test2::V1 was created.</p> <h2>SYNOPSIS</h2>
<h3>RECOMMENDED</h3><pre><code>    use Test2::V1 -utf8;
    T2-&gt;ok(1, "pass");
    T2-&gt;is({1 =&gt; 1}, {1 =&gt; 1}, "Structures Match");
    # Note that prototypes do not work in method form:
    my @foo = (1, 2, 3);
    T2-&gt;is(scalar(@foo), 3, "Needed to force scalar context");
    T2-&gt;done_testing;</code></pre><h3>WORK LIKE V0 DID</h3><pre><code>    use Test2::V1 -ipP;
    ok(1, "pass");
    is({1 =&gt; 1}, {1 =&gt; 1}, "Structures Match");
    my @foo = (1, 2, 3);
    is(@foo, 3, "Prototype forces @foo into scalar context");
    # You still have access to T2
    T2-&gt;ok(1, "Another Pass");
    done_testing;</code></pre><p>The "-ipP" argument is short for "-include, -pragmas, -plugins" which together enable all pragmas, plugins, and import all symbols.</p><p>Note: The order in which "i", "p", and "P" appear is not important; "-Ppi" and "-piP" and any other order are all perfectly valid.</p><h3>IMPORT ARGUMENT GUIDE</h3><dl> 
<dt>&quot;-P&quot; or &quot;-plugins&quot;</dt> 
<dd>Shortcut to include the following plugins: Test2::Plugin::UTF8, Test2::Plugin::SRand, Test2::Plugin::ExitSummary.</dd> 
<dt>&quot;-p&quot; or &quot;-pragmas&quot;</dt> 
<dd>Shortcut to enable the following pragmas: &quot;strict&quot;, &quot;warnings&quot;.</dd> 
<dt>&quot;-i&quot; or &quot;-import&quot;</dt> 
<dd>Shortcut to import all possible exports.</dd> 
<dt>&quot;-x&quot;</dt> 
<dd>Shortcut to import any sub that has '&amp;' in its prototype, things like &quot;dies { ... }&quot;, &quot;warns { ... }&quot;, etc. <p>While these can be used in method form: &quot;T2-&gt;dies(sub { ... })&quot; it is a little less convenient than having them imported. '-x' will import all of these, and any added in the future or included via an &quot;-include =&gt; ...&quot; import argument.</p> </dd> 
<dt>&quot;-ipP&quot;, &quot;-pPi&quot;, &quot;-pP&quot;, &quot;-Pix&quot;, etc..</dt> 
<dd>The &quot;i&quot;, &quot;p&quot;, &quot;P&quot;, and &quot;x&quot; short options may all be grouped in any order following a single dash.</dd> 
<dt>@EXPORT_LIST</dt> 
<dd>Any arguments provided that are not prefixed with a &quot;-&quot; will be assumed to be export requests. If there is an exported sub by the given name it will be imported into your namespace. If there is no such sub an exception will be thrown.</dd> 
<dt>&quot;!EXPORT_NAME&quot;</dt> 
<dd>You can prefix an export name with &quot;!&quot; to exclude it at import time. This is really only usedul when combined with &quot;-import&quot; or &quot;-i&quot;.</dd> 
<dt>&quot;EXPORT_NAME =&gt; { -as =&gt; &quot;ALT_NAME&quot; }&quot;</dt> 
 
<dt>&quot;EXPORT_NAME =&gt; { -prefix =&gt; &quot;PREFIX_&quot; }&quot;</dt> 
 
<dt>&quot;EXPORT_NAME =&gt; { -postfix =&gt; &quot;_POSTFIX&quot; }&quot;</dt> 
<dd>You may specify a hashref after an export name to rename it, or add a prefix/postfix to the name.</dd>
</dl><h3>RENAMING IMPORTS</h3><pre><code>    use Test2::V1 '-import', '!ok', ok =&gt; {-as =&gt; 'my_ok'};</code></pre><p>Explanation:</p><dl> 
<dt>'-import'</dt> 
<dd>Bring in ALL imports, no need to list them all by hand.</dd> 
<dt>'!ok'</dt> 
<dd>Do not import ok() (remove it from the list added by '-import')</dd> 
<dt>ok =&gt; {-as =&gt; 'my_ok'}</dt> 
<dd>Actually, go ahead and import ok() but under the name my_ok().</dd>
</dl><pre><code>If you did not add the '!ok' argument then you would have both ok() and my_ok()</code></pre><h2>PRAGMAS AND PLUGINS</h2>
<p><b>NO PRAGMAS ARE ENABLED BY DEFAULT</b> <b>ONLY THE EXIT SUMMARY PLUGIN IS STILL ENABLED BY DEFAULT</b></p>
<p>This is a significant departure from Test2::V0.</p>
<p>You can enable all of these with the &quot;-pP&quot; argument, which is short for &quot;-plugins, -pragmas&quot;. &quot;P&quot; is short for plugins, and &quot;p&quot; is short for pragmas. When using the single-letter form they may both be together following a single dash, and can be in any order. They may also be combined with &quot;i&quot; to bring in all imports. &quot;-p&quot; or &quot;-P&quot; ont heir own are also perfectly valid.</p>
<dl> 
<dt>strict</dt> 
<dd>You can enable this with any of these arguments: &quot;-strict&quot;, &quot;-p&quot;, &quot;-pragmas&quot;. <p>This enables strict for you.</p> </dd> 
<dt>warnings</dt> 
<dd>You can enable this with any of these arguments: &quot;-warnings&quot;, &quot;-p&quot;, &quot;-pragmas&quot;. <p>This enables warnings for you.</p> </dd> 
<dt>srand</dt> 
<dd>You can enable this in multiple ways:  <pre>    use Test2::V1 -srand
    use Test2::V1 -P
    use Test2::V1 -plugins
    </pre> <p>See Test2::Plugin::SRand.</p> <p>This will set the random seed to today's date.</p> <p>You can also set a random seed:</p>  <pre>    use Test2::V1 -srand =&gt; { seed =&gt; 'my seed' };
    </pre> </dd> 
<dt>utf8</dt> 
<dd>You can enable this in multiple ways:  <pre>    use Test2::V1 -utf8
    use Test2::V1 -P
    use Test2::V1 -plugins
    </pre> <p>See Test2::Plugin::UTF8.</p> <p>This will set the file, and all output handles (including formatter handles), to utf8. This will turn on the utf8 pragma for the current scope.</p> </dd> 
<dt>summary</dt> 
<dd>This is turned on by default. <p>You can avoid enabling it at import this way:</p>  <pre>    use Test2::V1 -summary =&gt; 0;
    </pre> <p>See Test2::Plugin::ExitSummary.</p> <p>This plugin has no configuration.</p> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>See Test2::Env for a list of meaningful environment variables.</p> <h2>API FUNCTIONS</h2>
<p>See Test2::API for these</p>
<dl> 
<dt>$ctx = T2-&gt;<b>context()</b></dt> 
 
<dt>$events = T2-&gt;intercept(sub { ... });</dt> 

</dl> <h2>THE <b>T2()</b> HANDLE</h2>
<p>The T2() subroutine imported into your namespace returns an instance of Test2::V1::Handle. This gives you a handle on all the tools included by default. It also creates a completely new namespace for use by your test that can have additional tools added to it.</p> <h3>ADDING/OVERRIDING TOOLS IN YOUR T2 HANDLE</h3>
<pre>    # Method 1
    use Test2::V1 T2 =&gt; {
        include =&gt; [
            ['Test2::Tools::MyTool', 'my_tool', 'my_other_tool'],
            ['Data::Dumper', 'Dumper'],
        ],
    };
    # Method 2
    use Test2::V1 T2 =&gt; {
        include =&gt; {
            'Test2::Tools::MyTool' =&gt; ['my_tool', 'my_other_tool'],
            'Data::Dumper'         =&gt; 'Dumper',
        },
    };
    # Method 3 (This also works with a hashref instead of an arrayref)
    use Test2::V1 -include =&gt; [
        ['Test2::Tools::MyTool', 'my_tool', 'my_other_tool'],
        ['Data::Dumper', 'Dumper'],
    ];
    # Method 4
    T2-&gt;include('Test2::Tools::MyTool', 'my_tool', 'my_other_tool');
    T2-&gt;include('Data::Dumper', 'Dumper');
    # Using them:
    T2-&gt;my_tool(...);
    T2-&gt;Dumper({hi =&gt; 'there'});
</pre>
<p>Note that you MAY override original tools such as <b>ok()</b>, <b>note()</b>, etc. by importing different copies this way. The first time you do this there should be no warnings or errors. If you pull in multiple tools of the same name an redefine warning is likely.</p>
<p>This also effects exports:</p>

<pre>    use Test2::V1 -import, -include =&gt; ['Data::Dumper'];
    print Dumper(&quot;Dumper can be imported from your include!&quot;);
</pre> <h3>OTHER HANDLE OPTIONS</h3>
<pre>    use Test2::V1 T2 =&gt; {
        include   =&gt; $ARRAYREF_OR_HASHREF,
        namespace =&gt; $NAMESPACE,
        base      =&gt; $BASE_PACKAGE // 'Test2::V1::Base',
        stomp     =&gt; $BOOL,
    };
</pre>
<dl> 
<dt>include =&gt; $ARRAYREF_OR_HASHREF</dt> 
<dd>See &quot;ADDING TOOLS TO YOUR T2 HANDLE&quot;.</dd> 
<dt>namespace =&gt; $NAMESPACE</dt> 
<dd>Normally a new namespace will be generated for you. You <b>CANNOT</b> rely on the package name being anything specific unless you provide your own. <p>The namespace here will be where any tools you 'include' will be imported into. It will also have its base class set to the base class you specify, or the Test2::V1::Base module if you do not provide any.</p> <p>If this namespace already has any symbols defined in it an exception will be thrown unless the &quot;stomp&quot; argument is set to true (not recommended).</p> </dd> 
<dt>stomp =&gt; $BOOL</dt> 
<dd>Used to allow the handle to stomp on an existing namespace (NOT RECOMMENDED).</dd> 
<dt>base =&gt; $BASE</dt> 
<dd>Set the base class from which functions should be inherited. Normally this is set to Test2::V1::Base. <p>Another interesting use case is to have multiple handles that use eachothers namespaces as base classes:</p>  <pre>    use Test2::V1;
    use Test2::V1::Handle(
        'T3',
        base    =&gt; T2-&gt;HANDLE_NAMESPACE,
        include =&gt; {'Alt::Ok' =&gt; 'ok'};
    );
    T3-&gt;ok(1, &quot;This uses ok() from Alt::Ok, but all other -&gt; methods are the original&quot;);
    T3-&gt;done_testing(); # Uses the original done_testing
    </pre> </dd>
</dl> <h2>EXAMPLE USE CASES</h2> <h3>OVERRIDING INCLUDED TOOLS WITH ALTERNATES</h3>
<p>Lets say you want to use the Test2::Warnings version of warning(), warnings() instead of the Test2::Tools::Warnings versions, and also wanted to import everything else Test2::Warnings provides.</p>

<pre>    use Test2::V1 -import, -include =&gt; ['Test2::Warnings'];
</pre>
<p>The &quot;-include =&gt; ['Test2::Warnings']&quot; option means we want to import the default set of imports from Test2::Warnings into our T2() handle's private namespace. This will override any methods that were also previously defined by default.</p>
<p>The &quot;-import&quot; option means we want to import all subs into the current namespace. This includes anything we got from Test2::Warnings, and we will get the Test2::Warnings version of those subs.</p>

<pre>    like(
        warning { warn 'xxx' }, # This is the Test2::Warnings version of 'warning'
        qr/xxx/,
        &quot;Got expected warning&quot;
    );
</pre> <h2>TOOLS</h2> <h3>TARGET</h3>
<p><i>Added to Test::V1 in 1.302217.</i></p>
<p>See Test2::Tools::Target.</p>
<p>You can specify a target class with the &quot;-target&quot; import argument. If you do not provide a target then $CLASS and CLASS() will not be imported.</p>

<pre>    use Test2::V1 -target =&gt; 'My::Class';
    print $CLASS;  # My::Class
    print CLASS(); # My::Class
</pre>
<p>Or you can specify names:</p>

<pre>    use Test2::V1 -target =&gt; { pkg =&gt; 'Some::Package' };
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
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt><b>do_def()</b></dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd>
</dl> <h3>BASIC</h3>
<p>See Test2::Tools::Basic.</p>
<dl> 
<dt>ok($bool, $name)</dt> 
 
<dt>ok($bool, $name, @diag)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>pass($name)</dt> 
 
<dt>pass($name, @diag)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>fail($name)</dt> 
 
<dt>fail($name, @diag)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>diag($message)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>note($message)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$todo = todo($reason)</dt> 
 
<dt>todo $reason =&gt; sub { ... }</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>skip($reason, $count)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>plan($count)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>skip_all($reason)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt><b>done_testing()</b></dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>bail_out($reason)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd>
</dl> <h3>COMPARE</h3>
<p>See Test2::Tools::Compare.</p>
<dl> 
<dt>is($got, $want, $name)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>isnt($got, $do_not_want, $name)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>like($got, qr/match/, $name)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>unlike($got, qr/mismatch/, $name)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = match(qr/pattern/)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = mismatch(qr/pattern/)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = validator(sub { return $bool })</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = hash { ... }</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = array { ... }</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = bag { ... }</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = object { ... }</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = meta { ... }</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = number($num)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = string($str)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = bool($bool)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = check_isa($class_name)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = in_set(@things)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = not_in_set(@things)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = check_set(@things)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = item($thing)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = item($idx =&gt; $thing)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = field($name =&gt; $val)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = call($method =&gt; $expect)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = call_list($method =&gt; $expect)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = call_hash($method =&gt; $expect)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = prop($name =&gt; $expect)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = check($thing)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = T()</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = F()</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = D()</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = <b>DF()</b></dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = E()</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = <b>DNE()</b></dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = <b>FDNE()</b></dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = U()</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = L()</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = exact_ref($ref)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt><b>end()</b></dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt><b>etc()</b></dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>filter_items { grep { ... } @_ }</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$check = event $type =&gt; ...</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>@checks = fail_events $type =&gt; ...</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd>
</dl> <h3>CLASSIC COMPARE</h3>
<p>See Test2::Tools::ClassicCompare.</p>
<dl> 
<dt>cmp_ok($got, $op, $want, $name)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd>
</dl> <h3>SUBTEST</h3>
<p>See Test2::Tools::Subtest.</p>
<dl> 
<dt>subtest $name =&gt; sub { ... };</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i> <p>(Note: This is called subtest_buffered() in the Tools module.)</p> </dd>
</dl> <h3>CLASS</h3>
<p>See Test2::Tools::Class.</p>
<dl> 
<dt>can_ok($thing, @methods)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>isa_ok($thing, @classes)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>DOES_ok($thing, @roles)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd>
</dl> <h3>ENCODING</h3>
<p>See Test2::Tools::Encoding.</p>
<dl> 
<dt>set_encoding($encoding)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd>
</dl> <h3>EXPORTS</h3>
<p>See Test2::Tools::Exports.</p>
<dl> 
<dt>imported_ok('function', '$scalar', ...)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>not_imported_ok('function', '$scalar', ...)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd>
</dl> <h3>REF</h3>
<p>See Test2::Tools::Ref.</p>
<dl> 
<dt>ref_ok($ref, $type)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>ref_is($got, $want)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>ref_is_not($got, $do_not_want)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd>
</dl>
<p>See Test2::Tools::Refcount.</p>
<dl> 
<dt>is_refcount($ref, $count, $description)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>is_oneref($ref, $description)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$count = refcount($ref)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd>
</dl> <h3>MOCK</h3>
<p>See Test2::Tools::Mock.</p>
<dl> 
<dt>$control = mock ...</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$bool = mocked($thing)</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd>
</dl> <h3>EXCEPTION</h3>
<p>See Test2::Tools::Exception.</p>
<dl> 
<dt>$exception = dies { ... }</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$bool = lives { ... }</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$bool = try_ok { ... }</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd>
</dl> <h3>WARNINGS</h3>
<p>See Test2::Tools::Warnings.</p>
<dl> 
<dt>$count = warns { ... }</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$warning = warning { ... }</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$warnings_ref = warnings { ... }</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd> 
<dt>$bool = no_warnings { ... }</dt> 
<dd><i>Added to Test::V1 in 1.302217.</i></dd>
</dl> <h2>JUSTIFICATION</h2>
<p>Test2::V0 is a rich set of tools. But it made several assumptions about how it would be used. The assumptions are fairly good for new users writing simple scripts, but they can get in the way in many cases.</p> <h3>PROBLEMS WITH V0</h3>
<dl> 
<dt>Assumptions of strict/warnings</dt> 
<dd>Many people would put custom strict/warnings settings at the top of their tests, only to have them wiped out when they use Test2::V0.</dd> 
<dt>Assumptions of UTF8</dt> 
<dd>Occasionally you do not want this assumption. The way it impacts all your regular and test handles, as well as how your source is read, can be a problem if you are not working with UTF8, or have other plans entirly.</dd> 
<dt>Huge default set of exports, which can grow</dt> 
<dd>Sometimes you want to keep your namespace clean. <p>Sometimes you import a tool that does not conflict with anything in Test2::V0, then we go and add a new tool which conflicts with yours! We make a point not to break/remove exports, but there is no such commitment about adding new ones.</p> <p>Now the only default export is T2() which gives you a handle where all the tools we expose are provided as methods. You can also use the T2 module (Not bundled with Test-Simple) for use with an identical number of keystrokes, which allow you to leverage the prototypes on the original tool subroutines.</p> </dd>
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
