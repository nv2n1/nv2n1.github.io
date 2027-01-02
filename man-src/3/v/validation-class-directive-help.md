---
title: "Validation::Class::Directive::Help(3)"
name: "validation-class-directive-help"
section: "3"
letter: "v"
url: "/docs/linux/man/3-validation-class-directive-help/"
description: "Validation::Class::Directive::Help – Help Directive for Validation Class Field Definitions"
---

<p>Validation::Class::Directive::Help – Help Directive for Validation Class Field Definitions</p> <h2>VERSION</h2>
<p>version 7.900059</p> <h2>SYNOPSIS</h2>
<pre><code>    use Validation::Class::Simple;
    my $rules = Validation::Class::Simple-&gt;new(
        fields =&gt; {
            username =&gt; {
                help =&gt; q/A username was automatically generated for you
                at the time you registered your account. Check your email
                client for additional instructions./
            }
        }
    );</code></pre><h2>DESCRIPTION</h2>
<p>Validation::Class::Directive::Help is a core validation class field directive that holds the help-text statement(s) to be associated with specific fields which are useful when rendering form fields or when developing RESTful API resources.</p> <h2>AUTHOR</h2>
<p>Al Newkirk &lt;anewkirk@ana.io&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Al Newkirk.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
