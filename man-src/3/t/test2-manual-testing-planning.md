---
title: "Test2::Manual::Testing::Planning(3)"
name: "test2-manual-testing-planning"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-manual-testing-planning/"
description: "Test2::Manual::Testing::Planning – The many ways to set a plan."
---

<p>Test2::Manual::Testing::Planning – The many ways to set a plan.</p> <h2>DESCRIPTION</h2>
<p>This tutorial covers the many ways of setting a plan.</p> <h2>TEST COUNT</h2>
<p>The plan() function is provided by Test2::Tools::Basic. This function lets you specify an exact number of tests to run. This can be done at the start of testing, or at the end. This cannot be done partway through testing.</p>

<pre>    use Test2::Tools::Basic;
    plan(10); # 10 tests expected
    ...
</pre> <h2>DONE TESTING</h2>
<p>The done_testing() function is provided by Test2::Tools::Basic. This function will automatically set the plan to the number of tests that were run. This must be used at the very end of testing.</p>

<pre>    use Test2::Tools::Basic;
    ...
    done_testing();
</pre> <h2>SKIP ALL</h2>
<p>The skip_all() function is provided by Test2::Tools::Basic. This function will set the plan to 0, and exit the test immediately. You may provide a skip reason that explains why the test should be skipped.</p>

<pre>    use Test2::Tools::Basic;
    skip_all(&quot;This test will not run here&quot;) if ...;
    ...
</pre> <h2>CUSTOM PLAN EVENT</h2>
<p>A plan is simply an Test2::Event::Plan event that gets sent to the current hub. You could always write your own tool to set the plan.</p>

<pre>    use Test2::API qw/context/;
    sub set_plan {
        my $count = @_;
        my $ctx = context();
        $ctx-&gt;send_event('Plan', max =&gt; $count);
        $ctx-&gt;release;
        return $count;
    }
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
