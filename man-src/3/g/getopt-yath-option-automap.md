---
title: "Getopt::Yath::Option::AutoMap(3)"
name: "getopt-yath-option-automap"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-yath-option-automap/"
description: "Getopt::Yath::Option::AutoMap – Options that accept multiple values, but also provide a default if no values are provided."
---

<p>Getopt::Yath::Option::AutoMap – Options that accept multiple values, but also provide a default if no values are provided.</p> <h2>DESCRIPTION</h2>
<p>This is a combination of 'Auto' and 'Map' types. The no-arg form &quot;--opt&quot; will add the default key+value pairs to the hash. The &quot;--opt=KEY=VAL&quot; form will add additional values.</p> <h2>SYNOPSIS</h2>
<pre><code>    option env_var =&gt; (
        field          =&gt; 'env_vars',
        short          =&gt; 'E',
        type           =&gt; 'Map',
        long_examples  =&gt; [' VAR=VAL'],
        short_examples =&gt; ['VAR=VAL', ' VAR=VAL'],
        description    =&gt; 'Set environment variables',
        autofill       =&gt; sub { +{ HOME =&gt; $ENV{HOME}, USER =&gt; $ENV{USER} } },
    );</code></pre><h2>METHODS</h2>
<p>All methods from Getopt::Yath::Option::Map are inherited. The following are overridden or noteworthy:</p>
<dl> 
<dt>requires_arg: false</dt> 
 
<dt>allows_autofill: true</dt> 
 
<dt>requires_autofill: true</dt> 
<dd>&quot;--opt&quot; adds the autofill key/value pairs. &quot;--opt=KEY=VAL&quot; adds a specific pair.</dd>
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
