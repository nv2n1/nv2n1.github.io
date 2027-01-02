---
title: "Validation::Class::Directive::State(3)"
name: "validation-class-directive-state"
section: "3"
letter: "v"
url: "/docs/linux/man/3-validation-class-directive-state/"
description: "Validation::Class::Directive::State – State Directive for Validation Class Field Definitions"
---

<p>Validation::Class::Directive::State – State Directive for Validation Class Field Definitions</p> <h2>VERSION</h2>
<p>version 7.900059</p> <h2>SYNOPSIS</h2>
<pre><code>    use Validation::Class::Simple;
    my $rules = Validation::Class::Simple-&gt;new(
        fields =&gt; {
            address_state =&gt; {
                state =&gt; 1
            }
        }
    );
    # set parameters to be validated
    $rules-&gt;params-&gt;add($parameters);
    # validate
    unless ($rules-&gt;validate) {
        # handle the failures
    }</code></pre><h2>DESCRIPTION</h2>
<p>Validation::Class::Directive::State is a core validation class field directive that handles state validation for states in the USA. States will be validated against a list of state (case-insensitive abbreviated and long) names.</p>
<p>For example: ny, NY, New York, and new york will validate.</p> <h2>AUTHOR</h2>
<p>Al Newkirk &lt;anewkirk@ana.io&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Al Newkirk.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
