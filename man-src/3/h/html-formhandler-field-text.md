---
title: "HTML::FormHandler::Field::Text(3)"
name: "html-formhandler-field-text"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-field-text/"
description: "HTML::FormHandler::Field::Text – text field"
---

<p>HTML::FormHandler::Field::Text – text field</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>DESCRIPTION</h2>
<p>This is a simple text entry field. Widget type is 'text'.</p> <h2>METHODS</h2> <h3>size [integer]</h3>
<p>This is used in constructing HTML. It determines the size of the input field. The 'maxlength' field should be used as a constraint on the size of the field, not this attribute.</p> <h3>minlength [integer]</h3>
<p>This integer value, if non-zero, defines the minimum number of characters that must be entered.</p> <h3>maxlength [integer]</h3>
<p>A constraint on the maximum length of the text.</p> <h3>error messages</h3>
<p>Set error messages (text_minlength, text_maxlength):</p>

<pre>    has_field 'my_text' =&gt; ( type =&gt; 'Text', messages =&gt;
        {  'text_minlength' =&gt; 'Field is too short',
           'text_maxlength' =&gt; 'Field is too long',
        } );
</pre> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
