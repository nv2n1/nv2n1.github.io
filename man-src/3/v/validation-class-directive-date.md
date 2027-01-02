---
title: "Validation::Class::Directive::Date(3)"
name: "validation-class-directive-date"
section: "3"
letter: "v"
url: "/docs/linux/man/3-validation-class-directive-date/"
description: "Validation::Class::Directive::Date – Date Directive for Validation Class Field Definitions"
---

<p>Validation::Class::Directive::Date – Date Directive for Validation Class Field Definitions</p> <h2>VERSION</h2>
<p>version 7.900059</p> <h2>SYNOPSIS</h2>
<pre><code>    use Validation::Class::Simple;
    my $rules = Validation::Class::Simple-&gt;new(
        fields =&gt; {
            creation_date  =&gt; {
                date =&gt; 1
            }
        }
    );
    # set parameters to be validated
    $rules-&gt;params-&gt;add($parameters);
    # validate
    unless ($rules-&gt;validate) {
        # handle the failures
    }</code></pre><h2>DESCRIPTION</h2>
<p>Validation::Class::Directive::Date is a core validation class field directive that provides validation of simple date formats.</p>
<ul> <li>alternative argument: an-array-of-options</li> <li>option: dmy e.g. 27-12-2006 or 27-12-06</li> <li>option: mdy e.g. 12-27-2006 or 12-27-06</li> <li>option: ymd e.g. 2006-12-27 or 06-12-27</li> <li>option: dMy e.g. 27 December 2006 or 27 Dec 2006</li> <li>option: Mdy e.g. December 27, 2006 or Dec 27, 2006 (comma optional)</li> <li>option: My e.g. December 2006 or Dec 2006</li> <li>option: my e.g. 12/2006 <p>This directive can be passed a single value or an array of values:</p>  <pre>    fields =&gt; {
        creation_date  =&gt; {
            date =&gt; ['dmy', 'mdy']
        }
    }
    </pre> </li>
</ul> <h2>AUTHOR</h2>
<p>Al Newkirk &lt;anewkirk@ana.io&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Al Newkirk.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
