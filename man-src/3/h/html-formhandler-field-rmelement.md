---
title: "HTML::FormHandler::Field::RmElement(3)"
name: "html-formhandler-field-rmelement"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-field-rmelement/"
description: "HTML::FormHandler::Field::RmElement"
---

<p>HTML::FormHandler::Field::RmElement – field to support repeatable javascript remove</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>EXAMPLE field for rendering an RmElement field for doing javascript removals of repeatable elements.</p><p>You probably want to make your own.</p><p>The main requirements are that the button have 1) the 'rm_element' class, 2) a 'data-rep-elem-id' attribute that contains the id of the repeatable instance that you want to remove ("$self-&gt;parent-&gt;id").</p><p>This field should be a subfield of the Repeatable, probably either first or last.</p><h2>NAME</h2>
<p>HTML::FormHandler::Field::RmElement</p> <h2>ATTRIBUTES</h2>
<pre>    has_field 'rm_element' =&gt; ( type =&gt; 'RmElement',
        value =&gt; 'Remove',
    );
</pre> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
