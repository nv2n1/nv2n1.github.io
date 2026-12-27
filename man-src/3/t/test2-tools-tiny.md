---
title: "Test2::Tools::Tiny(3)"
name: "test2-tools-tiny"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-tools-tiny/"
description: "Test2::Tools::Tiny – Tiny set of tools for unfortunate souls who cannot use Test2::Suite."
---

<p>Test2::Tools::Tiny – Tiny set of tools for unfortunate souls who cannot use Test2::Suite.</p> <h2>DESCRIPTION</h2>
<p>You should really look at Test2::Suite. This package is some very basic essential tools implemented using Test2. This exists only so that Test2 and other tools required by Test2::Suite can be tested. This is the package Test2 uses to test itself.</p> <h2>USE Test2::Suite INSTEAD</h2>
<p>Use Test2::Suite if at all possible.</p> <h2>EXPORTS</h2>
<dl> 
<dt>ok($bool, $name)</dt> 
 
<dt>ok($bool, $name, @diag)</dt> 
<dd>Run a simple assertion.</dd> 
<dt>is($got, $want, $name)</dt> 
 
<dt>is($got, $want, $name, @diag)</dt> 
<dd>Assert that 2 strings are the same.</dd> 
<dt>isnt($got, $do_not_want, $name)</dt> 
 
<dt>isnt($got, $do_not_want, $name, @diag)</dt> 
<dd>Assert that 2 strings are not the same.</dd> 
<dt>like($got, $regex, $name)</dt> 
 
<dt>like($got, $regex, $name, @diag)</dt> 
<dd>Check that the input string matches the regex.</dd> 
<dt>unlike($got, $regex, $name)</dt> 
 
<dt>unlike($got, $regex, $name, @diag)</dt> 
<dd>Check that the input string does not match the regex.</dd> 
<dt>is_deeply($got, $want, $name)</dt> 
 
<dt>is_deeply($got, $want, $name, @diag)</dt> 
<dd>Check 2 data structures. Please note that this is a <i>DUMB</i> implementation that compares the output of Data::Dumper against both structures.</dd> 
<dt>diag($msg)</dt> 
<dd>Issue a diagnostics message to STDERR.</dd> 
<dt>note($msg)</dt> 
<dd>Issue a diagnostics message to STDOUT.</dd> 
<dt>skip_all($reason)</dt> 
<dd>Skip all tests.</dd> 
<dt>todo $reason =&gt; sub { ... }</dt> 
<dd>Run a block in TODO mode.</dd> 
<dt>plan($count)</dt> 
<dd>Set the plan.</dd> 
<dt><b>done_testing()</b></dt> 
<dd>Set the plan to the current test count.</dd> 
<dt>$warnings = warnings { ... }</dt> 
<dd>Capture an arrayref of warnings from the block.</dd> 
<dt>$exception = exception { ... }</dt> 
<dd>Capture an exception.</dd> 
<dt>tests $name =&gt; sub { ... }</dt> 
<dd>Run a subtest.</dd> 
<dt>$output = capture { ... }</dt> 
<dd>Capture STDOUT and STDERR output. <p>Result looks like this:</p>  <pre>    {
        STDOUT =&gt; &quot;...&quot;,
        STDERR =&gt; &quot;...&quot;,
    }
    </pre> </dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2 can be found at &lt;https://github.com/Test-More/test-more/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;https://dev.perl.org/licenses/&gt;</p>
