---
title: "HTML::FormFu::Constraint::Callback(3)"
name: "html-formfu-constraint-callback"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-constraint-callback/"
description: "HTML::FormFu::Constraint::Callback – Code Callback Constraint"
---

<p>HTML::FormFu::Constraint::Callback – Code Callback Constraint</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    $field-&gt;constraint({
        type =&gt; 'Callback',
        callback =&gt; \&amp;foo,
    });
    ---
    elements:
      - type: Text
        name: foo
        constraints:
          - type: Callback
            callback: "main::my_constraint"
    sub foo {
        my ( $value, $params ) = @_;
        # return true or false
    }</code></pre><h2>DESCRIPTION</h2>
<p>The first argument passed to the callback is the submitted value for the associated field. The second argument passed to the callback is a hashref of name/value pairs for all input fields.</p>
<p>This constraint doesn't honour the not() value.</p> <h2>METHODS</h2> <h3>callback</h3>
<p>Arguments: \&amp;code-reference</p>
<p>Arguments: &quot;subroutine-name&quot;</p> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Constraint</p>
<p>HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
