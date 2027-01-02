---
title: "Validation::Class::Directive::Alias(3)"
name: "validation-class-directive-alias"
section: "3"
letter: "v"
url: "/docs/linux/man/3-validation-class-directive-alias/"
description: "Validation::Class::Directive::Alias – Alias Directive for Validation Class Field Definitions"
---

<p>Validation::Class::Directive::Alias – Alias Directive for Validation Class Field Definitions</p> <h2>VERSION</h2>
<p>version 7.900059</p> <h2>SYNOPSIS</h2>
<pre><code>    use Validation::Class::Simple;
    my $rules = Validation::Class::Simple-&gt;new(
        fields =&gt; {
            login  =&gt; {
                alias =&gt; 'username'
            }
        }
    );
    # set parameters to be validated
    $rules-&gt;params-&gt;add($parameters);
    # validate
    unless ($rules-&gt;validate) {
        # handle the failures
    }</code></pre><h2>DESCRIPTION</h2>
<p>Validation::Class::Directive::Alias is a core validation class field directive that provides the ability to map arbitrary parameter names with a field's parameter value.</p>
<dl> 
<dt>•</dt> 
<dd>alternative argument: an-array-of-aliases <p>This directive can be passed a single value or an array of values:</p>  <pre>    fields =&gt; {
        login  =&gt; {
            alias =&gt; ['username', 'email_address']
        }
    }
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Al Newkirk &lt;anewkirk@ana.io&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Al Newkirk.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
