---
title: "MooseX::Params::Validate::Exception::ValidationFailedForTypeConstraint(3)"
name: "moosex-params-validate-exception-validationfailedfortypeconstraint"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-params-validate-exception-validationfailedfortypeconstraint/"
description: "MooseX::Params::Validate::Exception::ValidationFailedForTypeConstraint – Exception thrown when a type constraint check fails"
---

<p>MooseX::Params::Validate::Exception::ValidationFailedForTypeConstraint – Exception thrown when a type constraint check fails</p> <h2>VERSION</h2>
<p>version 0.21</p> <h2>SYNOPSIS</h2>
<pre><code>    use MooseX::Params::Validate qw( validated_list );
    use Scalar::Util qw( blessed );
    use Try::Tiny;
    try {
        my @p = validated_list( @_, foo =&gt; { isa =&gt; 'Str' } );
    }
    catch {
        if (
            blessed $_
            &amp;&amp; $_-&gt;isa(
                'MooseX::Params::Validate::Exception::ValidationFailedForTypeConstraint'
            )
            ) {
            ...;
        }
    };</code></pre><h2>DESCRIPTION</h2>
<p>This class provides information about type constraint failures.</p> <h2>METHODS</h2>
<p>This class provides the following methods:</p> <h3>$e-&gt;<b>parameter()</b></h3>
<p>This returns a string describing the parameter, something like &quot;The 'foo' parameter&quot; or &quot;Parameter #1&quot;.</p> <h3>$e-&gt;<b>value()</b></h3>
<p>This is the value that failed the type constraint check.</p> <h3>$e-&gt;<b>type()</b></h3>
<p>This is the type constraint object that did not accept the value.</p> <h2>STRINGIFICATION</h2>
<p>This object stringifies to a reasonable error message.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 - 2015 by Stevan Little &lt;stevan@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
