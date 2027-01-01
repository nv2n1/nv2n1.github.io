---
title: "HTML::FormFu::Validator(3)"
name: "html-formfu-validator"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-validator/"
description: "HTML::FormFu::Validator – Validator Base Class"
---

<p>HTML::FormFu::Validator – Validator Base Class</p> <h2>VERSION</h2>
<p>version 2.07</p>    <h2>CORE VALIDATORS</h2>
<dl> 
<dt>HTML::FormFu::Validator::Callback</dt> 

</dl> <h2>BEST PRACTICES</h2>
<p>Try to avoid using callbacks if possible. Below is a more maintainable and reusable approach, which also keeps the code out of the controller.</p>
<p>A normal application's directory would contain:</p>

<pre>    lib/HTML/FormFu/Constraint/MyApp/
    lib/HTML/FormFu/Validator/MyApp/
    lib/HTML/FormFu/Plugin/MyApp/
    etc.
</pre>
<p>Then, the form config file would just need:</p>

<pre>    validator: 'MyApp::SomeValidator'
</pre>
<p>And the class would be something like this:</p>

<pre>    package HTML::FormFu::Validator::MyApp::SomeValidator;
    use Moose;
    extends 'HTML::FormFu::Validator';
    sub validate_value {
        my ( $self, $value, $params ) = @_;
        my $c = $self-&gt;form-&gt;stash-&gt;{context};
        return 1 if $c-&gt;model('DBIC')-&gt;is_valid($value);
        # assuming you want to return a custom error message
        # which perhaps includes something retrieved from the model
        # otherwise, just return 0
        die HTML::FormFu::Exception::Validator-&gt;new({
            message =&gt; 'custom error message',
        });
    }
    1;
</pre> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
