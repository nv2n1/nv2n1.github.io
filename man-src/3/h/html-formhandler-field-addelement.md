---
title: "HTML::FormHandler::Field::AddElement(3)"
name: "html-formhandler-field-addelement"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-field-addelement/"
description: "HTML::FormHandler::Field::AddElement"
---

<p>HTML::FormHandler::Field::AddElement – Field to support repeatable javascript add</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>EXAMPLE field for rendering an AddElement field for doing javascript additions of repeatable elements.</p><p>You probably want to make your own.</p><p>The main requirements are that the button have 1) the 'add_element' class, 2) a 'data-rep-id' attribute that contains the id of the repeatable to which you want to add an element.</p><h2>NAME</h2>
<p>HTML::FormHandler::Field::AddElement</p> <h2>ATTRIBUTES</h2>
<pre>    has_field 'add_element' =&gt; ( type =&gt; 'AddElement', repeatable =&gt; 'foo',
        value =&gt; 'Add another foo',
    );
</pre> <h3>repeatable</h3>
<p>Requires the name of a Repeatable sibling field.</p> <h3>value</h3>
<p>The value of the button that's rendered, 'Add Element' by default.</p> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
