---
title: "Test2::Manual::Testing::Migrating(3)"
name: "test2-manual-testing-migrating"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-manual-testing-migrating/"
description: "Test2::Manual::Testing::Migrating – How to migrate existing tests from Test::More to Test2."
---

<p>Test2::Manual::Testing::Migrating – How to migrate existing tests from Test::More to Test2.</p> <h2>DESCRIPTION</h2>
<p>This tutorial covers the conversion of an existing test. This tutorial assumes you have a test written using Test::More.</p> <h2>LEGACY TEST</h2>
<p>This tutorial will be converting this example test one section at a time:</p>
<p>&quot;t/example.t&quot;:</p>

<pre>    #####################
    # Boilerplate
    use strict;
    use warnings;
    use Test::More tests =&gt; 14;
    use_ok 'Scalar::Util';
    require_ok 'Exporter';
    #####################
    # Simple assertions (no changes)
    ok(1, &quot;pass&quot;);
    is(&quot;apple&quot;, &quot;apple&quot;, &quot;Simple string compare&quot;);
    like(&quot;foo bar baz&quot;, qr/bar/, &quot;Regex match&quot;);
    #####################
    # Todo
    {
        local $TODO = &quot;These are todo&quot;;
        ok(0, &quot;oops&quot;);
    }
    #####################
    # Deep comparisons
    is_deeply([1, 2, 3], [1, 2, 3], &quot;Deep comparison&quot;);
    #####################
    # Comparing references
    my $ref = [1];
    is($ref, $ref, &quot;Check that we have the same ref both times&quot;);
    #####################
    # Things that are gone
    ok(eq_array([1], [1]), &quot;array comparison&quot;);
    ok(eq_hash({a =&gt; 1}, {a =&gt; 1}), &quot;hash comparison&quot;);
    ok(eq_set([1, 3, 2], [1, 2, 3]), &quot;set comparison&quot;);
    note explain([1, 2, 3]);
    {
        package THING;
        sub new { bless({}, shift) }
    }
    my $thing = new_ok('THING');
    #####################
    # Tools that changed
    isa_ok($thing, 'THING', '$thing');
    can_ok(__PACKAGE__, qw/ok is/);
</pre> <h2>BOILERPLATE</h2>
<p>BEFORE:</p>

<pre>    use strict;
    use warnings;
    use Test::More tests =&gt; 14;
    use_ok 'Scalar::Util';
    require_ok 'Exporter';
</pre>
<p>AFTER:</p>

<pre>    use Test2::V0;
    plan(11);
    use Scalar::Util;
    require Exporter;
</pre>
<dl> 
<dt>Replace Test::More with Test2::V0</dt> 
<dd>Test2::V0 is the recommended bundle. In a full migration you will want to replace Test::More with the Test2::V0 bundle. <p><b>Note:</b> You should always double check the latest Test2 to see if there is a new recommended bundle. When writing a new test you should always use the newest Test::V# module. Higher numbers are newer version.</p> </dd> 
<dt>NOTE: srand</dt> 
<dd>When srand is on (default) it can cause problems with things like File::Temp which will end up attempting the same &quot;random&quot; filenames for every test process started on a given day (or sharing the same seed). <p>If this is a problem for you then please disable srand when loading Test2::V0:</p>  <pre>    use Test2::V0 -no_srand =&gt; 1;
    </pre> </dd> 
<dt>Stop using <b>use_ok()</b></dt> 
<dd>use_ok() has been removed. a &quot;use MODULE&quot; statement will throw an exception on failure anyway preventing the test from passing. <p>If you <i>REALLY</i> want/need to assert that the file loaded you can use the ok module:</p>  <pre>    use ok 'Scalar::Util';
    </pre> <p>The main difference here is that there is a space instead of an underscore.</p> </dd> 
<dt>Stop using <b>require_ok()</b></dt> 
<dd>&quot;require_ok&quot; has been removed just like &quot;use_ok&quot;. There is no ok module equivalent here. Just use &quot;require&quot;.</dd> 
<dt>Remove strict/warnings (optional)</dt> 
<dd>The Test2::V0 bundle turns strict and warnings on for you.</dd> 
<dt>Change where the plan is set</dt> 
<dd>Test2 does not allow you to set the plan at import. In the old code you would pass &quot;tests =&gt; 11&quot; as an import argument. In Test2 you either need to use the plan() function to set the plan, or use done_testing() at the end of the test. <p>If your test already uses done_testing() you can keep that and no plan changes are necessary.</p> <p><b>Note:</b> We are also changing the plan from 14 to 11, that is because we dropped &quot;use_ok&quot;, &quot;require_ok&quot;, and we will be dropping one more later on. This is why done_testing() is recommended over a set plan.</p> </dd>
</dl> <h2>SIMPLE ASSERTIONS</h2>
<p>The vast majority of assertions will not need any changes:</p>

<pre>    #####################
    # Simple assertions (no changes)
    ok(1, &quot;pass&quot;);
    is(&quot;apple&quot;, &quot;apple&quot;, &quot;Simple string compare&quot;);
    like(&quot;foo bar baz&quot;, qr/bar/, &quot;Regex match&quot;);
</pre> <h2>TODO</h2>
<pre>    {
        local $TODO = &quot;These are todo&quot;;
        ok(0, &quot;oops&quot;);
    }
</pre>
<p>The $TODO package variable is gone. You now have a todo() function.</p>
<p>There are 2 ways this can be used:</p>
<dl> 
<dt>todo $reason =&gt; sub { ... }</dt> 
<dd> <pre>    todo &quot;These are todo&quot; =&gt; sub {
        ok(0, &quot;oops&quot;);
    };
    </pre> <p>This is the cleanest way to do a todo. This will make all assertions inside the codeblock into TODO assertions.</p> </dd> 
<dt>{ my $TODO = todo $reason; ... }</dt> 
<dd> <pre>    {
        my $TODO = todo &quot;These are todo&quot;;
        ok(0, &quot;oops&quot;);
    }
    </pre> <p>This is a system that emulates the old way. Instead of modifying a global $TODO variable you create a todo object with the todo() function and assign it to a lexical variable. Once the todo object falls out of scope the TODO ends.</p> </dd>
</dl> <h2>DEEP COMPARISONS</h2>
<pre>    is_deeply([1, 2, 3], [1, 2, 3], &quot;Deep comparison&quot;);
</pre>
<p>Deep comparisons are easy, simply replace is_deeply() with is().</p>

<pre>    is([1, 2, 3], [1, 2, 3], &quot;Deep comparison&quot;);
</pre> <h2>COMPARING REFERENCES</h2>
<pre>    my $ref = [1];
    is($ref, $ref, &quot;Check that we have the same ref both times&quot;);
</pre>
<p>The is() function provided by Test::More forces both arguments into strings, which makes this a comparison of the reference addresses. Test2's is() function is a deep comparison, so this will still pass, but fails to actually test what we want (that both references are the same exact ref, not just identical structures.)</p>
<p>We now have the ref_is() function that does what we really want, it ensures both references are the same reference. This function does the job better than the original, which could be thrown off by string overloading.</p>

<pre>    my $ref = [1];
    ref_is($ref, $ref, &quot;Check that we have the same ref both times&quot;);
</pre> <h2>TOOLS THAT ARE GONE</h2>
<pre>    ok(eq_array([1], [1]), &quot;array comparison&quot;);
    ok(eq_hash({a =&gt; 1}, {a =&gt; 1}), &quot;hash comparison&quot;);
    ok(eq_set([1, 3, 2], [1, 2, 3]), &quot;set comparison&quot;);
    note explain([1, 2, 3]);
    {
        package THING;
        sub new { bless({}, shift) }
    }
    my $thing = new_ok('THING');
</pre>
<p>&quot;eq_array&quot;, &quot;eq_hash&quot; and &quot;eq_set&quot; have been considered deprecated for a very long time, Test2 does not provide them at all. Instead you can just use is():</p>

<pre>    is([1], [1], &quot;array comparison&quot;);
    is({a =&gt; 1}, {a =&gt; 1}, &quot;hash comparison&quot;);
</pre>
<p>&quot;eq_set&quot; is a tad more complicated, see Test2::Tools::Compare for an explanation:</p>

<pre>    is([1, 3, 2], bag { item 1; item 2; item 3; end }, &quot;set comparison&quot;);
</pre>
<p>explain() has a rocky history. There have been arguments about how it should work. Test2 decided to simply not include explain() to avoid the arguments. You can instead directly use Data::Dumper:</p>

<pre>    use Data::Dumper;
    note Dumper([1, 2, 3]);
</pre>
<p>new_ok() is gone. The implementation was complicated, and did not add much value:</p>

<pre>    {
        package THING;
        sub new { bless({}, shift) }
    }
    my $thing = THING-&gt;new;
    ok($thing, &quot;made a new thing&quot;);
</pre>
<p>The complete section after the conversion is:</p>

<pre>    is([1], [1], &quot;array comparison&quot;);
    is({a =&gt; 1}, {a =&gt; 1}, &quot;hash comparison&quot;);
    is([1, 3, 2], bag { item 1; item 2; item 3; end }, &quot;set comparison&quot;);
    use Data::Dumper;
    note Dumper([1, 2, 3]);
    {
        package THING;
        sub new { bless({}, shift) }
    }
    my $thing = THING-&gt;new;
    ok($thing, &quot;made a new thing&quot;);
</pre> <h2>TOOLS THAT HAVE CHANGED</h2>
<pre>    isa_ok($thing, 'THING', '$thing');
    can_ok(__PACKAGE__, qw/ok is/);
</pre>
<p>In Test::More these functions are very confusing, and most people use them wrong!</p>
<p>isa_ok() from Test::More takes a thing, a class/reftype to check, and then uses the third argument as an alternative display name for the first argument (NOT a test name!).</p>
<p>can_ok() from Test::More is not consistent with &quot;isa_ok&quot; as all arguments after the first are subroutine names.</p>
<p>Test2 fixes this by making both functions consistent and obvious:</p>

<pre>    isa_ok($thing, ['THING'], 'got a THING');
    can_ok(__PACKAGE__, [qw/ok is/], &quot;have expected subs&quot;);
</pre>
<p>You will note that both functions take a thing, an arrayref as the second argument, then a test name as the third argument.</p> <h2>FINAL VERSION</h2>
<pre>    #####################
    # Boilerplate
    use Test2::V0;
    plan(11);
    use Scalar::Util;
    require Exporter;
    #####################
    # Simple assertions (no changes)
    ok(1, &quot;pass&quot;);
    is(&quot;apple&quot;, &quot;apple&quot;, &quot;Simple string compare&quot;);
    like(&quot;foo bar baz&quot;, qr/bar/, &quot;Regex match&quot;);
    #####################
    # Todo
    todo &quot;These are todo&quot; =&gt; sub {
        ok(0, &quot;oops&quot;);
    };
    #####################
    # Deep comparisons
    is([1, 2, 3], [1, 2, 3], &quot;Deep comparison&quot;);
    #####################
    # Comparing references
    my $ref = [1];
    ref_is($ref, $ref, &quot;Check that we have the same ref both times&quot;);
    #####################
    # Things that are gone
    is([1], [1], &quot;array comparison&quot;);
    is({a =&gt; 1}, {a =&gt; 1}, &quot;hash comparison&quot;);
    is([1, 3, 2], bag { item 1; item 2; item 3; end }, &quot;set comparison&quot;);
    use Data::Dumper;
    note Dumper([1, 2, 3]);
    {
        package THING;
        sub new { bless({}, shift) }
    }
    my $thing = THING-&gt;new;
    #####################
    # Tools that changed
    isa_ok($thing, ['THING'], 'got a THING');
    can_ok(__PACKAGE__, [qw/ok is/], &quot;have expected subs&quot;);
</pre> <h2>SEE ALSO</h2>
<p>Test2::Manual - Primary index of the manual.</p> <h2>SOURCE</h2>
<p>The source code repository for Test2-Manual can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
