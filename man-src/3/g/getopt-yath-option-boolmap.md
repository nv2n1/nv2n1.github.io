---
title: "Getopt::Yath::Option::BoolMap(3)"
name: "getopt-yath-option-boolmap"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-yath-option-boolmap/"
description: "Getopt::Yath::Option::BoolMap – Options that take multiple boolean values."
---

<p>Getopt::Yath::Option::BoolMap – Options that take multiple boolean values.</p> <h2>DESCRIPTION</h2>
<p>Match several --OPTION-XXX and --no-OPTION-XXX options based on a given regex, populates a hashref where each option found is given a true or false value depending on if it has the --no- prefix.</p> <h2>SYNOPSIS</h2>
<pre><code>    option features =&gt; (
        type =&gt; 'BoolMap',
        clear =&gt; sub { {features =&gt; 0} },
        pattern =&gt; qr/feature-(.+)/,
        description =&gt; 'Match '--feature-(foo), --no-feature-(foo), etc and set {foo =&gt; $BOOL} in the 'features' option',
    );</code></pre><h2>METHODS</h2>
<p>All methods from Getopt::Yath::Option::Map are inherited. The following are overridden or noteworthy:</p>
<dl> 
<dt>requires_arg</dt> 
<dd>Depends on the value of the &quot;requires_arg&quot; attribute. Defaults to false.</dd> 
<dt>custom_matches</dt> 
<dd>Returns a coderef that matches command-line arguments against the &quot;pattern&quot; regex. When &quot;--MATCH&quot; is used the key gets a true value; when &quot;--no-MATCH&quot; is used it gets a false value.</dd> 
<dt>no_arg_value</dt> 
<dd>Returns the option's field name with a value of 1.</dd>
</dl> <h2>ADDITIONAL ATTRIBUTES</h2>
<dl> 
<dt>pattern =&gt; qr/.../</dt> 
<dd><b>Required.</b> A regex pattern (with a capture group) that is embedded into &quot;qr/^--(no-)?$pattern$/&quot;. The first capture group from the pattern is used as the hash key.</dd> 
<dt>requires_arg =&gt; BOOL</dt> 
<dd>If true, the option requires an argument. Defaults to false.</dd> 
<dt>custom_matches =&gt; sub { ... }</dt> 
<dd>Optional coderef to override the default matching logic. Receives the option object, the input string, and the parse state.</dd>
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
