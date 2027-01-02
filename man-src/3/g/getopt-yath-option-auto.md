---
title: "Getopt::Yath::Option::Auto(3)"
name: "getopt-yath-option-auto"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-yath-option-auto/"
description: "Getopt::Yath::Option::Auto – Options with default values that also accept arguments."
---

<p>Getopt::Yath::Option::Auto – Options with default values that also accept arguments.</p> <h2>DESCRIPTION</h2>
<p>This type has an 'autofill' value that is used if no argument is provided to the parameter, IE &quot;--opt&quot;. But can also be given a specific value using &quot;--opt=val&quot;. It <b>DOES NOT</b> support &quot;--opt VAL&quot; which will most likely result in an exception.</p> <h2>SYNOPSIS</h2>
<pre><code>    option help =&gt; (
        type     =&gt; 'Auto',
        autofill =&gt; 'ALL',    # Default to all if no subtitle
        short    =&gt; 'h',
        description    =&gt; "Show help, optionally just show a specific subtitle from help output",
        short_examples =&gt; ['', '=Subtitle'],
        long_examples  =&gt; ['', '=Subtitle'],
    );</code></pre><h2>METHODS</h2>
<p>All methods from Getopt::Yath::Option::Scalar are inherited. The following are overridden or noteworthy:</p>
<dl> 
<dt>requires_arg: false</dt> 
 
<dt>allows_autofill: true</dt> 
 
<dt>requires_autofill: true</dt> 
<dd>&quot;--opt&quot; uses the autofill value. &quot;--opt=val&quot; uses the provided value. &quot;--opt VAL&quot; is <b>not</b> supported (the next argument is not consumed).</dd> 
<dt>can_set_env: true</dt> 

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
