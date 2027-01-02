---
title: "Validation::Class::Directive::Between(3)"
name: "validation-class-directive-between"
section: "3"
letter: "v"
url: "/docs/linux/man/3-validation-class-directive-between/"
description: "Validation::Class::Directive::Between – Between Directive for Validation Class Field Definitions"
---

<p>Validation::Class::Directive::Between – Between Directive for Validation Class Field Definitions</p> <h2>VERSION</h2>
<p>version 7.900059</p> <h2>SYNOPSIS</h2>
<pre><code>    use Validation::Class::Simple;
    my $rules = Validation::Class::Simple-&gt;new(
        fields =&gt; {
            person_age  =&gt; {
                between =&gt; '18-95'
            }
        }
    );
    # set parameters to be validated
    $rules-&gt;params-&gt;add($parameters);
    # validate
    unless ($rules-&gt;validate) {
        # handle the failures
    }</code></pre><h2>DESCRIPTION</h2>
<p>Validation::Class::Directive::Between is a core validation class field directive that provides the ability to validate the numeric range of the associated parameters.</p>
<dl> 
<dt>•</dt> 
<dd>alternative argument: an-array-of-numbers <p>This directive can be passed a single value or an array of values:</p>  <pre>    fields =&gt; {
        person_age  =&gt; {
            between =&gt; [18, 95]
        }
    }
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Al Newkirk &lt;anewkirk@ana.io&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Al Newkirk.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
