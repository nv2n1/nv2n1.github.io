---
title: "Test2::Tools::Basic(3)"
name: "test2-tools-basic"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-tools-basic/"
description: "Test2::Tools::Basic – Test2 implementation of the basic testing tools."
---

<p>Test2::Tools::Basic – Test2 implementation of the basic testing tools.</p> <h2>DESCRIPTION</h2>
<p>This is a Test2 based implementation of the more basic tools originally provided by Test::More. Not all Test::More tools are provided by this package, only the basic/simple ones. Some tools have been modified for better diagnostics capabilities.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Tools::Basic;
    ok($x, "simple test");
    if ($passing) {
        pass('a passing test');
    }
    else {
        fail('a failing test');
    }
    diag "This is a diagnostics message on STDERR";
    note "This is a diagnostics message on STDOUT";
    {
        my $todo = todo "Reason for todo";
        ok(0, "this test is todo");
    }
    ok(1, "this test is not todo");
    todo "reason" =&gt; sub {
        ok(0, "this test is todo");
    };
    ok(1, "this test is not todo");
    SKIP: {
        skip "This will wipe your drive";
        # This never gets run:
        ok(!system('sudo rm -rf /'), "Wipe drive");
    }
    done_testing;</code></pre><h2>EXPORTS</h2>
<p>All subs are exported by default.</p> <h3>PLANNING</h3>
<dl> 
<dt>plan($num)</dt> 
 
<dt>plan('tests' =&gt; $num)</dt> 
 
<dt>plan('skip_all' =&gt; $reason)</dt> 
<dd>Set the number of tests that are expected. This must be done first or last, never in the middle of testing. <p>For legacy compatibility you can specify 'tests' as the first argument before the number. You can also use this to skip all with the 'skip_all' prefix, followed by a reason for skipping.</p> </dd> 
<dt>skip_all($reason)</dt> 
<dd>Set the plan to 0 with a reason, then exit true. This should be used before any tests are run.</dd> 
<dt>done_testing</dt> 
<dd>Used to mark the end of testing. This is a safe way to have a dynamic or unknown number of tests.</dd> 
<dt>bail_out($reason)</dt> 
<dd>Invoked when something has gone horribly wrong: stop everything, kill all threads and processes, end the process with a false exit status.</dd>
</dl> <h3>ASSERTIONS</h3>
<dl> 
<dt>ok($bool)</dt> 
 
<dt>ok($bool, $name)</dt> 
 
<dt>ok($bool, $name, @diag)</dt> 
<dd>Simple assertion. If $bool is true the test passes, and if it is false the test fails. The test name is optional, and all arguments after the name are added as diagnostics message if and only if the test fails. If the test passes all the diagnostics arguments will be ignored.</dd> 
<dt><b>pass()</b></dt> 
 
<dt>pass($name)</dt> 
<dd>Fire off a passing test (a single Ok event). The name is optional</dd> 
<dt><b>fail()</b></dt> 
 
<dt>fail($name)</dt> 
 
<dt>fail($name, @diag)</dt> 
<dd>Fire off a failing test (a single Ok event). The name and diagnostics are optional.</dd>
</dl> <h3>DIAGNOSTICS</h3>
<dl> 
<dt>diag(@messages)</dt> 
<dd>Write diagnostics messages. All items in @messages will be joined into a single string with no separator. When using TAP, diagnostics are sent to STDERR. <p>Returns false, so as to preserve failure.</p> </dd> 
<dt>note(@messages)</dt> 
<dd>Write note-diagnostics messages. All items in @messages will be joined into a single string with no separator. When using TAP, notes are sent to STDOUT.</dd>
</dl> <h3>META</h3>
<dl> 
<dt>$todo = todo($reason)</dt> 
 
<dt>todo $reason =&gt; sub { ... }</dt> 
<dd>This is used to mark some results as TODO. TODO means that the test may fail, but will not cause the overall test suite to fail. <p>There are two ways to use this. The first is to use a codeblock, and the TODO will only apply to the codeblock.</p>  <pre>    ok(1, &quot;before&quot;); # Not TODO
    todo 'this will fail' =&gt; sub {
        # This is TODO, as is any other test in this block.
        ok(0, &quot;blah&quot;);
    };
    ok(1, &quot;after&quot;); # Not TODO
    </pre> <p>The other way is to use a scoped variable. TODO will end when the variable is destroyed or set to undef.</p>  <pre>    ok(1, &quot;before&quot;); # Not TODO
    {
        my $todo = todo 'this will fail';
        # This is TODO, as is any other test in this block.
        ok(0, &quot;blah&quot;);
    };
    ok(1, &quot;after&quot;); # Not TODO
    </pre> <p>This is the same thing, but without the &quot;{...}&quot; scope.</p>  <pre>    ok(1, &quot;before&quot;); # Not TODO
    my $todo = todo 'this will fail';
    ok(0, &quot;blah&quot;); # TODO
    $todo = undef;
    ok(1, &quot;after&quot;); # Not TODO
    </pre> </dd> 
<dt>skip($why)</dt> 
 
<dt>skip($why, $count)</dt> 
<dd>This is used to skip some tests. This requires you to wrap your tests in a block labeled &quot;SKIP:&quot;. This is somewhat magical. If no $count is specified then it will issue a single result. If you specify $count it will issue that many results.  <pre>    SKIP: {
        skip &quot;This will wipe your drive&quot;;
        # This never gets run:
        ok(!system('sudo rm -rf /'), &quot;Wipe drive&quot;);
    }
    </pre> </dd>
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
