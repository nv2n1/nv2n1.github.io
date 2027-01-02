---
title: "Validation::Class::Directive::Validation(3)"
name: "validation-class-directive-validation"
section: "3"
letter: "v"
url: "/docs/linux/man/3-validation-class-directive-validation/"
description: "Validation::Class::Directive::Validation – Validation Directive for Validation Class Field Definitions"
---

<p>Validation::Class::Directive::Validation – Validation Directive for Validation Class Field Definitions</p> <h2>VERSION</h2>
<p>version 7.900059</p> <h2>SYNOPSIS</h2>
<pre><code>    use Validation::Class::Simple;
    my $rules = Validation::Class::Simple-&gt;new(
        fields =&gt; {
            example_data =&gt; {
                validation =&gt; sub {
                    my ($self, $proto, $field, $params) = @_;
                    # user-defined validation should return true/false
                }
            }
        }
    );
    # set parameters to be validated
    $rules-&gt;params-&gt;add($parameters);
    # validate
    unless ($rules-&gt;validate) {
        # handle the failures
    }</code></pre><h2>DESCRIPTION</h2>
<p>Validation::Class::Directive::Validation is a core validation class field directive that is used to execute user-defined validation routines. This directive always takes a sub-routine and should return true or false.</p> <h2>AUTHOR</h2>
<p>Al Newkirk &lt;anewkirk@ana.io&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Al Newkirk.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
