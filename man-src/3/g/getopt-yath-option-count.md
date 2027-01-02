---
title: "Getopt::Yath::Option::Count(3)"
name: "getopt-yath-option-count"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-yath-option-count/"
description: "Getopt::Yath::Option::Count – Option that can be incremented as a counter."
---

<p>Getopt::Yath::Option::Count – Option that can be incremented as a counter.</p> <h2>DESCRIPTION</h2>
<p>Is an integer value, default is to start at 0. &quot;--opt&quot; increments the counter. &quot;--no-opt&quot; resets the counter. &quot;--opt=VAL&quot; can be used to specify a desired count.</p> <h2>SYNOPSIS</h2>
<pre><code>    option verbose =&gt; (
        type =&gt; 'Count',
        short =&gt; 'v',
        description =&gt; "Increase the verbosity level",
        initialize =&gt; 0,
    );</code></pre><h2>METHODS</h2>
<p>All methods from Getopt::Yath::Option are inherited. The following are overridden or noteworthy:</p>
<dl> 
<dt>requires_arg: false</dt> 
 
<dt>allows_arg: true</dt> 
<dd>&quot;--opt&quot; increments the counter, &quot;--opt=N&quot; sets it to N, &quot;--no-opt&quot; resets it to 0.</dd> 
<dt>allows_shortval: false</dt> 
<dd>The &quot;-oVAL&quot; form is disabled so that &quot;-vvv&quot; can increment the counter multiple times.</dd> 
<dt>is_populated: always true</dt> 
<dd>Counters are always considered populated since they default to 0.</dd> 
<dt>can_set_env: true</dt> 
<dd>Count options can set environment variables.</dd>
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
