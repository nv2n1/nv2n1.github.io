---
title: "Validation::Class::Directive::Options(3)"
name: "validation-class-directive-options"
section: "3"
letter: "v"
url: "/docs/linux/man/3-validation-class-directive-options/"
description: "Validation::Class::Directive::Options – Options Directive for Validation Class Field Definitions"
---

<p>Validation::Class::Directive::Options – Options Directive for Validation Class Field Definitions</p> <h2>VERSION</h2>
<p>version 7.900059</p> <h2>SYNOPSIS</h2>
<pre><code>    use Validation::Class::Simple;
    my $rules = Validation::Class::Simple-&gt;new(
        fields =&gt; {
            user_role =&gt; {
                options =&gt; 'Client'
            }
        }
    );
    # set parameters to be validated
    $rules-&gt;params-&gt;add($parameters);
    # validate
    unless ($rules-&gt;validate) {
        # handle the failures
    }</code></pre><h2>DESCRIPTION</h2>
<p>Validation::Class::Directive::Options is a core validation class field directive that holds an enumerated list of values to be validated against the associated parameters.</p>
<dl> 
<dt>•</dt> 
<dd>alternative argument: an-array-of-user-defined-options <p>This directive can be passed a single value or an array of values:</p>  <pre>    fields =&gt; {
        user_role =&gt; {
            options =&gt; ['Client', 'Employee', 'Administrator']
        }
    }
    # the following examples are useful for plugins (and other code)
    # that may want to otherwise identify option values
    fields =&gt; {
        user_role =&gt; {
            options =&gt; [
                '1|Client',
                '2|Employee',
                '3|Administrator'
            ]
        }
    }
    # please note:
    # declaring options as &quot;keyed-options&quot; will cause the validation of
    # the option's key and NOT the option's value
    fields =&gt; {
        user_role =&gt; {
            options =&gt; [
                [ 1 =&gt; 'Client' ],
                [ 2 =&gt; 'Employee' ],
                [ 3 =&gt; 'Administrator' ]
            ]
        }
    }
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Al Newkirk &lt;anewkirk@ana.io&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Al Newkirk.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
