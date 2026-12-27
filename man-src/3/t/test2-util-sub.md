---
title: "Test2::Util::Sub(3)"
name: "test2-util-sub"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-util-sub/"
description: "Test2::Util::Sub – Tools for inspecting and manipulating subs."
---

<p>Test2::Util::Sub – Tools for inspecting and manipulating subs.</p> <h2>DESCRIPTION</h2>
<p>Utilities used by Test2::Tools to inspect and manipulate subroutines.</p> <h2>EXPORTS</h2>
<p>All exports are optional, you must specify subs to import.</p>
<dl> 
<dt>$name = sub_name(\&amp;sub)</dt> 
<dd>Get the name of the sub.</dd> 
<dt>my $hr = sub_info(\&amp;code)</dt> 
<dd>This returns a hashref with information about the sub:  <pre>    {
        ref        =&gt; \&amp;code,
        cobj       =&gt; $cobj,
        name       =&gt; &quot;Some::Mod::code&quot;,
        file       =&gt; &quot;Some/Mod.pm&quot;,
        package    =&gt; &quot;Some::Mod&quot;,
        # Note: These have been adjusted based on guesswork.
        start_line =&gt; 22,
        end_line   =&gt; 42,
        lines      =&gt; [22, 42],
        # Not a bug, these lines are different!
        all_lines  =&gt; [23, 25, ..., 39, 41],
    };
    </pre> </dd>
</dl> <dl> 
<dt>$info-&gt;{ref} =&gt; \&amp;code</dt> 
<dd>This is the original sub passed to sub_info().</dd> 
<dt>$info-&gt;{cobj} =&gt; $cobj</dt> 
<dd>This is the c-object representation of the coderef.</dd> 
<dt>$info-&gt;{name} =&gt; &quot;Some::Mod::code&quot;</dt> 
<dd>This is the name of the coderef. For anonymous coderefs this may end with '__ANON__'. Also note that the package 'main' is special, and 'main::' may be omitted.</dd> 
<dt>$info-&gt;{file} =&gt; &quot;Some/Mod.pm&quot;</dt> 
<dd>The file in which the sub was defined.</dd> 
<dt>$info-&gt;{package} =&gt; &quot;Some::Mod&quot;</dt> 
<dd>The package in which the sub was defined.</dd> 
<dt>$info-&gt;{start_line} =&gt; 22</dt> 
 
<dt>$info-&gt;{end_line} =&gt; 42</dt> 
 
<dt>$info-&gt;{lines} =&gt; [22, 42]</dt> 
<dd>These three fields are the <i>adjusted</i> start line, end line, and array with both. It is important to note that these lines have been adjusted and may not be accurate. <p>The lines are obtained by walking the ops. As such, the first line is the line of the first statement, and the last line is the line of the last statement. This means that in multi-line subs the lines are usually off by 1. The lines in these keys will be adjusted for you if it detects a multi-line sub.</p> </dd> 
<dt>$info-&gt;{all_lines} =&gt; [23, 25, ..., 39, 41]</dt> 
<dd>This is an array with the lines of every statement in the sub. Unlike the other line fields, these have not been adjusted for you.</dd>
</dl>  <h2>SOURCE</h2>
<p>The source code repository for Test2-Suite can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 
 
<dt>Kent Fredric &lt;kentnl@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
