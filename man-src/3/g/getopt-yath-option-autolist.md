---
title: "Getopt::Yath::Option::AutoList(3)"
name: "getopt-yath-option-autolist"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-yath-option-autolist/"
description: "Getopt::Yath::Option::AutoList – Options with a default list of values"
---

<p>Getopt::Yath::Option::AutoList – Options with a default list of values</p> <h2>DESCRIPTION</h2>
<p>This is a combination of 'Auto' and 'List' types. The no-arg form &quot;--opt&quot; will add the default values(s) to the list. The &quot;--opt=VAL&quot; form will add additional values.</p> <h2>SYNOPSIS</h2>
<pre><code>    option do_things =&gt; (
        type =&gt; 'AutoList',
        autofill =&gt; sub { qw/foo bar baz/ },
    );</code></pre><h2>METHODS</h2>
<p>All methods from Getopt::Yath::Option::List are inherited. The following are overridden or noteworthy:</p>
<dl> 
<dt>requires_arg: false</dt> 
 
<dt>allows_autofill: true</dt> 
 
<dt>requires_autofill: true</dt> 
<dd>&quot;--opt&quot; adds the autofill value(s) to the list. &quot;--opt=VAL&quot; adds a specific value.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Getopt-Yath can be found at &lt;http://github.com/Test-More/Getopt-Yath/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt;</p>
