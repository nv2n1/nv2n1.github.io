---
title: "Validation::Class::Directive::Creditcard(3)"
name: "validation-class-directive-creditcard"
section: "3"
letter: "v"
url: "/docs/linux/man/3-validation-class-directive-creditcard/"
description: "Validation::Class::Directive::Creditcard – Creditcard Directive for Validation Class Field Definitions"
---

<p>Validation::Class::Directive::Creditcard – Creditcard Directive for Validation Class Field Definitions</p> <h2>VERSION</h2>
<p>version 7.900059</p> <h2>SYNOPSIS</h2>
<pre><code>    use Validation::Class::Simple;
    my $rules = Validation::Class::Simple-&gt;new(
        fields =&gt; {
            person_cc  =&gt; {
                creditcard =&gt; 1
            }
        }
    );
    # set parameters to be validated
    $rules-&gt;params-&gt;add($parameters);
    # validate
    unless ($rules-&gt;validate) {
        # handle the failures
    }</code></pre><h2>DESCRIPTION</h2>
<p>Validation::Class::Directive::Creditcard is a core validation class field directive that provides validation for american express, bankcard, diners card, discover card, electron, enroute, jcb, maestro, mastercard, solo, switch, visa and voyager credit cards.</p>
<ul> <li>alternative argument: an-array-of-options</li> <li>option: amex</li> <li>option: bankcard</li> <li>option: diners</li> <li>option: disc</li> <li>option: electron</li> <li>option: enroute</li> <li>option: jcb</li> <li>option: maestro</li> <li>option: mastercard</li> <li>option: solo</li> <li>option: switch</li> <li>option: visa</li> <li>option: voyager <p>This directive can be passed a single value or an array of values:</p>  <pre>    fields =&gt; {
        person_cc  =&gt; {
            creditcard =&gt; ['visa', 'mastercard']
        }
    }
    </pre> </li>
</ul> <h2>AUTHOR</h2>
<p>Al Newkirk &lt;anewkirk@ana.io&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Al Newkirk.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
