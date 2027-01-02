---
title: "Validation::Class::Directive::Error(3)"
name: "validation-class-directive-error"
section: "3"
letter: "v"
url: "/docs/linux/man/3-validation-class-directive-error/"
description: "Validation::Class::Directive::Error – Error Directive for Validation Class Field Definitions"
---

<p>Validation::Class::Directive::Error – Error Directive for Validation Class Field Definitions</p> <h2>VERSION</h2>
<p>version 7.900059</p> <h2>SYNOPSIS</h2>
<pre><code>    use Validation::Class::Simple;
    my $rules = Validation::Class::Simple-&gt;new(
        fields =&gt; {
            username =&gt; {
                error =&gt; 'This is not a valid username'
            }
        }
    );
    # set parameters to be validated
    $rules-&gt;params-&gt;add($parameters);
    # validate
    unless ($rules-&gt;validate) {
        # handle the failures
    }</code></pre><h2>DESCRIPTION</h2>
<p>Validation::Class::Directive::Error is a core validation class field directive that holds the error message that will supersede any other error messages that attempt to register errors at the field-level for the associated field.</p> <h2>AUTHOR</h2>
<p>Al Newkirk &lt;anewkirk@ana.io&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Al Newkirk.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
