---
title: "Test2::Tools::Exception(3)"
name: "test2-tools-exception"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-tools-exception/"
description: "Test2::Tools::Exception – Test2 based tools for checking exceptions"
---

<p>Test2::Tools::Exception – Test2 based tools for checking exceptions</p> <h2>DESCRIPTION</h2>
<p>This is the Test2 implementation of code used to test exceptions. This is similar to Test::Fatal, but it intentionally does much less.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Tools::Exception qw/dies lives/;
    like(
        dies { die 'xxx' },
        qr/xxx/,
        "Got exception"
    );
    ok(lives { ... }, "did not die") or note($@);</code></pre><h2>EXPORTS</h2>
<p>All subs are exported by default.</p>
<dl> 
<dt>$e = dies { ... }</dt> 
<dd>This will trap any exception the codeblock throws. If no exception is thrown the sub will return undef. If an exception is thrown it will be returned. This function preserves $@, it will not be altered from its value before the sub is called.</dd> 
<dt>$bool = lives { ... }</dt> 
<dd>This will trap any exception thrown in the codeblock. It will return true when there is no exception, and false when there is. $@ is preserved from before the sub is called when there is no exception. When an exception is trapped $@ will have the exception so that you can look at it.</dd> 
<dt>$bool = try_ok { ... }</dt> 
 
<dt>$bool = try_ok { ... } &quot;Test Description&quot;</dt> 
<dd>This will run the code block trapping any exception. If there is no exception a passing event will be issued. If the test fails a failing event will be issued, and the exception will be reported as diagnostics. <p><b>Note:</b> This function does not preserve $@ on failure, it will be set to the exception the codeblock throws, this is by design so that you can obtain the exception if desired.</p> </dd>
</dl> <h2>DIFFERENCES FROM TEST::FATAL</h2>
<p>Test::Fatal sets $Test::Builder::Level such that failing tests inside the exception block will report to the line where exception() is called. I disagree with this, and think the actual line of the failing test is more important. Ultimately, though Test::Fatal cannot be changed, people probably already depend on that behavior.</p> <h2>SOURCE</h2>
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
