---
title: "HTML::FormHandler::Moose::Role(3)"
name: "html-formhandler-moose-role"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-moose-role/"
description: "HTML::FormHandler::Moose::Role – to add sugar to roles"
---

<p>HTML::FormHandler::Moose::Role – to add sugar to roles</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>Enables the use of field specification sugar (has_field) in roles. Use this module instead of " use Moose::Role; "</p><pre><code>   package MyApp::Form::Foo;
   use HTML::FormHandler::Moose::Role;
   has_field 'username' =&gt; ( type =&gt; 'Text', ... );
   has_field 'something_else' =&gt; ( ... );
   no HTML::FormHandler::Moose::Role;
   1;</code></pre><h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
