---
title: "Validation::Class::Directive::Default(3)"
name: "validation-class-directive-default"
section: "3"
letter: "v"
url: "/docs/linux/man/3-validation-class-directive-default/"
description: "Validation::Class::Directive::Default – Default Directive for Validation Class Field Definitions"
---

<p>Validation::Class::Directive::Default – Default Directive for Validation Class Field Definitions</p> <h2>VERSION</h2>
<p>version 7.900059</p> <h2>SYNOPSIS</h2>
<pre><code>    use Validation::Class::Simple;
    my $rules = Validation::Class::Simple-&gt;new(
        fields =&gt; {
            access_code  =&gt; {
                default =&gt; 'demo123'
            }
        }
    );
    # set parameters to be validated
    $rules-&gt;params-&gt;add($parameters);
    # validate
    unless ($rules-&gt;validate) {
        # handle the failures
    }</code></pre><h2>DESCRIPTION</h2>
<p>Validation::Class::Directive::Default is a core validation class field directive that holds the value which should be used if no parameter is supplied.</p>
<dl> 
<dt>•</dt> 
<dd>alternative argument: a-coderef-returning-a-default-value <p>This directive can be passed a single value or a coderef which should return the value to be used as the default value:</p>  <pre>    fields =&gt; {
        access_code =&gt; {
            default =&gt; sub {
                my $self = shift; # this coderef will receive a context object
                return join '::', lc __PACKAGE__, time();
            }
        }
    }
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Al Newkirk &lt;anewkirk@ana.io&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Al Newkirk.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
