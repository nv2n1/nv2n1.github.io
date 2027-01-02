---
title: "Validation::Class::Directive::Decimal(3)"
name: "validation-class-directive-decimal"
section: "3"
letter: "v"
url: "/docs/linux/man/3-validation-class-directive-decimal/"
description: "Validation::Class::Directive::Decimal – Decimal Directive for Validation Class Field Definitions"
---

<p>Validation::Class::Directive::Decimal – Decimal Directive for Validation Class Field Definitions</p> <h2>VERSION</h2>
<p>version 7.900059</p> <h2>SYNOPSIS</h2>
<pre><code>    use Validation::Class::Simple;
    my $rules = Validation::Class::Simple-&gt;new(
        fields =&gt; {
            amount_paid  =&gt; {
                decimal =&gt; 1
            }
        }
    );
    # set parameters to be validated
    $rules-&gt;params-&gt;add($parameters);
    # validate
    unless ($rules-&gt;validate) {
        # handle the failures
    }</code></pre><h2>DESCRIPTION</h2>
<p>Validation::Class::Directive::Decimal is a core validation class field directive that provides validation of floating point integers.</p>
<ul> <li>alternative argument: a-single-variable-value</li> <li>option: 0 e.g. Any number of decimal places, including none</li> <li>option: 1 e.g. Any number of decimal places greater than 0, or a float|double</li> <li>option: $n e.g. Exactly that many number of decimal places <p>This directive can be passed a single value only:</p>  <pre>    fields =&gt; {
        amount_paid  =&gt; {
            decimal =&gt; 2 # 2 decimal places
        }
    }
    </pre> </li>
</ul> <h2>AUTHOR</h2>
<p>Al Newkirk &lt;anewkirk@ana.io&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Al Newkirk.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
