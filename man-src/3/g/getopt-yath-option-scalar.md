---
title: "Getopt::Yath::Option::Scalar(3)"
name: "getopt-yath-option-scalar"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-yath-option-scalar/"
description: "Getopt::Yath::Option::Scalar – Option type for basic scalar values."
---

<p>Getopt::Yath::Option::Scalar – Option type for basic scalar values.</p> <h2>DESCRIPTION</h2>
<p>Takes a scalar value. A value is required. Can be used as &quot;--opt VAL&quot; or &quot;--opt=val&quot;. &quot;--no-opt&quot; can be used to clear the value.</p> <h2>SYNOPSIS</h2>
<pre><code>    option name =&gt; (
        short =&gt; 'n',
        type =&gt; 'Scalar',
        description =&gt; 'Specify the name',
        long_examples =&gt; [ ' foo'],
        short_examples =&gt; [ ' foo'],
        default =&gt; 'john',
    );</code></pre><h2>METHODS</h2>
<p>All methods from Getopt::Yath::Option are inherited. The following are overridden or noteworthy:</p>
<dl> 
<dt>requires_arg: true</dt> 
<dd>A value must be provided (&quot;--opt VALUE&quot; or &quot;--opt=VALUE&quot;).</dd> 
<dt>can_set_env: true</dt> 
<dd>Scalar options can set environment variables. Negated env vars (&quot;!VAR&quot;) are supported.</dd>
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
