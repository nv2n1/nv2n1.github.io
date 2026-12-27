---
title: "Test2::Manual::Tooling::Subtest(3)"
name: "test2-manual-tooling-subtest"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-manual-tooling-subtest/"
description: "Test2::Manual::Tooling::Subtest – How to implement a tool that makes use of subtests."
---

<p>Test2::Manual::Tooling::Subtest – How to implement a tool that makes use of subtests.</p> <h2>DESCRIPTION</h2>
<p>Subtests are a nice way of making related events visually, and architecturally distinct.</p> <h2>WHICH TYPE OF SUBTEST DO I NEED?</h2>
<p>There are 2 types of subtest. The first type is subtests with user-supplied coderefs, such as the subtest() function itself. The second type is subtest that do not have any user supplied coderefs.</p>
<p>So which type do you need? The answer to that is simple, if you are going to let the user define the subtest with their own codeblock, you have the first type, otherwise you have the second.</p>
<p>In either case, you will still need use the same API function: &quot;Test2::API::run_subtest&quot;.</p> <h3>SUBTEST WITH USER SUPPLIED CODEREF</h3>
<p>This example will emulate the &quot;subtest&quot; function.</p>

<pre>    use Test2::API qw/context run_subtest/;
    sub my_subtest {
        my ($name, $code) = @_;
        # Like any other tool, you need to acquire a context, if you do not then
        # things will not report the correct file and line number.
        my $ctx = context();
        my $bool = run_subtest($name, $code);
        $ctx-&gt;release;
        return $bool;
    }
</pre>
<p>This looks incredibly simple... and it is. run_subtest() does all the hard work for you. This will issue an Test2::Event::Subtest event with the results of the subtest. The subtest event itself will report to the proper file and line number due to the context you acquired (even though it does not <i>look</i> like you used the context.</p>
<p>run_subtest() can take additional arguments:</p>

<pre>    run_subtest($name, $code, \%params, @args);
</pre>
<dl> 
<dt>@args</dt> 
<dd>This allows you to pass arguments into the codeblock that gets run.</dd> 
<dt>\%params</dt> 
<dd>This is a hashref of parameters. Currently there are 3 possible parameters:</dd>
</dl> <dl> 
<dt>buffered =&gt; $bool</dt> 
<dd>This will turn the subtest into the new style buffered subtest. This type of subtest is recommended, but not default.</dd> 
<dt>inherit_trace =&gt; $bool</dt> 
<dd>This is used for tool-side coderefs.</dd> 
<dt>no_fork =&gt; $bool</dt> 
<dd>react to forking/threading inside the subtest itself. In general you are unlikely to need/want this parameter.</dd>
</dl>  <h3>SUBTEST WITH TOOL-SIDE CODEREF</h3>
<p>This is particularly useful if you want to turn a tool that wraps other tools into a subtest. For this we will be using the tool we created in Test2::Manual::Tooling::Nesting.</p>

<pre>    use Test2::API qw/context run_subtest/;
    sub check_class {
        my $class = shift;
        my $ctx = context();
        my $code = sub {
            my $obj = $class-&gt;new;
            is($obj-&gt;foo, 'foo', &quot;got foo&quot;);
            is($obj-&gt;bar, 'bar', &quot;got bar&quot;);
        };
        my $bool = run_subtest($class, $code, {buffered =&gt; 1, inherit_trace =&gt; 1});
        $ctx-&gt;release;
        return $bool;
    }
</pre>
<p>The run_subtest() function does all the heavy lifting for us. All we need to do is give the function a name, a coderef to run, and the &quot;inherit_trace =&gt; 1&quot; parameter. The &quot;buffered =&gt; 1&quot; parameter is optional, but recommended.</p>
<p>The &quot;inherit_trace&quot; parameter tells the subtest tool that the contexts acquired inside the nested tools should use the same trace as the subtest itself. For user-supplied codeblocks you do not use inherit_trace because you want errors to report to the user-supplied file+line.</p> <h2>SEE ALSO</h2>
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
