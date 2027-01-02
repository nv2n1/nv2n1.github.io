---
title: "Getopt::Yath::Option::Bool(3)"
name: "getopt-yath-option-bool"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-yath-option-bool/"
description: "Getopt::Yath::Option::Bool – Option type for boolean values (no arguments)"
---

<p>Getopt::Yath::Option::Bool – Option type for boolean values (no arguments)</p> <h2>DESCRIPTION</h2>
<p>Is either on or off. &quot;--opt&quot; will turn it on. &quot;--no-opt&quot; will turn it off. Default is off unless the &quot;default&quot; is parameter is provided.</p> <h2>SYNOPSIS</h2>
<pre><code>    option dry_run =&gt; (
        type =&gt; 'Bool',
        description =&gt; "Only pretend to do stuff",
        default =&gt; 0,
    );</code></pre><h2>METHODS</h2>
<p>All methods from Getopt::Yath::Option are inherited. The following are overridden or noteworthy:</p>
<dl> 
<dt>requires_arg: false</dt> 
 
<dt>allows_arg: false</dt> 
<dd>Bool options take no argument. &quot;--opt&quot; turns it on, &quot;--no-opt&quot; turns it off.</dd> 
<dt>can_set_env: true</dt> 
<dd>Bool options can set environment variables. Negated env vars (&quot;!VAR&quot;) are supported and will invert the boolean value.</dd> 
<dt>get_default_value</dt> 
<dd>Returns 0 by default unless a custom &quot;default&quot; is provided.</dd>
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
