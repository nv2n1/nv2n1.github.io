---
title: "Validation::Class::Directive::Pattern(3)"
name: "validation-class-directive-pattern"
section: "3"
letter: "v"
url: "/docs/linux/man/3-validation-class-directive-pattern/"
description: "Validation::Class::Directive::Pattern – Pattern Directive for Validation Class Field Definitions"
---

<p>Validation::Class::Directive::Pattern – Pattern Directive for Validation Class Field Definitions</p> <h2>VERSION</h2>
<p>version 7.900059</p> <h2>SYNOPSIS</h2>
<pre><code>    use Validation::Class::Simple;
    my $rules = Validation::Class::Simple-&gt;new(
        fields =&gt; {
            company_email =&gt; {
                pattern =&gt; qr/\@company\.com$/
            }
        }
    );
    # set parameters to be validated
    $rules-&gt;params-&gt;add($parameters);
    # validate
    unless ($rules-&gt;validate) {
        # handle the failures
    }</code></pre><h2>DESCRIPTION</h2>
<p>Validation::Class::Directive::Pattern is a core validation class field directive that validates simple patterns and complex regular expressions.</p>
<dl> 
<dt>•</dt> 
<dd>alternative argument: an-array-of-something <p>This directive can be passed a regexp object or a simple pattern. A simple pattern is a string where the `#` character matches digits and the `X` character matches alphabetic characters.</p>  <pre>    fields =&gt; {
        task_date =&gt; {
            pattern =&gt; '##-##-####'
        },
        task_time =&gt; {
            pattern =&gt; '##:##:##'
        }
    }
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Al Newkirk &lt;anewkirk@ana.io&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Al Newkirk.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
