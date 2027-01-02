---
title: "Validation::Class::Directive::Filters(3)"
name: "validation-class-directive-filters"
section: "3"
letter: "v"
url: "/docs/linux/man/3-validation-class-directive-filters/"
description: "Validation::Class::Directive::Filters – Filters Directive for Validation Class Field Definitions"
---

<p>Validation::Class::Directive::Filters – Filters Directive for Validation Class Field Definitions</p> <h2>VERSION</h2>
<p>version 7.900059</p> <h2>SYNOPSIS</h2>
<pre><code>    use Validation::Class::Simple;
    my $rules = Validation::Class::Simple-&gt;new(
        fields =&gt; {
            user_ident =&gt; {
                filters =&gt; 'trim'
            }
        }
    );
    # set parameters to be validated
    $rules-&gt;params-&gt;add($parameters);
    # validate
    unless ($rules-&gt;validate) {
        # handle the failures
    }</code></pre><h2>DESCRIPTION</h2>
<p>Validation::Class::Directive::Filters is a core validation class field directive that specifies which filter should be executed on the associated field.</p>
<ul> <li>alternative argument: an-array-of-options</li> <li>option: trim e.g. remove leading/trailing spaces</li> <li>option: strip e.g. replace multiple spaces with one space</li> <li>option: lowercase e.g. convert to lowercase</li> <li>option: uppercase e.g. convert to uppercase</li> <li>option: titlecase e.g. uppercase first letter of each word; all else lowercase</li> <li>option: autocase e.g. uppercase first letter of each word</li> <li>option: capitalize e.g. uppercase the first letter</li> <li>option: alphanumeric e.g. remove non-any alphanumeric characters</li> <li>option: numeric e.g. remove any non-numeric characters</li> <li>option: alpha e.g. remove any non-alpha characters</li> <li>option: decimal e.g. preserve only numeric, dot and comma characters <p>This directive can be passed a single value or an array of values:</p>  <pre>    fields =&gt; {
        user_ident =&gt; {
            filters =&gt; ['trim', 'strip']
        }
    }
    </pre> </li>
</ul> <h2>AUTHOR</h2>
<p>Al Newkirk &lt;anewkirk@ana.io&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Al Newkirk.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
