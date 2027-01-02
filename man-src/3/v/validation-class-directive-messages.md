---
title: "Validation::Class::Directive::Messages(3)"
name: "validation-class-directive-messages"
section: "3"
letter: "v"
url: "/docs/linux/man/3-validation-class-directive-messages/"
description: "Validation::Class::Directive::Messages – Messages Directive for Validation Class Field Definitions"
---

<p>Validation::Class::Directive::Messages – Messages Directive for Validation Class Field Definitions</p> <h2>VERSION</h2>
<p>version 7.900059</p> <h2>SYNOPSIS</h2>
<pre><code>    use Validation::Class::Simple;
    my $rules = Validation::Class::Simple-&gt;new(
        fields =&gt; {
            username =&gt; {
                required   =&gt; 1,
                min_length =&gt; 5,
                messages =&gt; {
                    required   =&gt; '%s is mandatory',
                    min_length =&gt; '%s is not the correct length'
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
<p>Validation::Class::Directive::Messages is a core validation class field directive that holds error message which will supersede the default error messages of the associated directives.</p> <h2>AUTHOR</h2>
<p>Al Newkirk &lt;anewkirk@ana.io&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Al Newkirk.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
