---
title: "HTML::FormHandler::Moose(3)"
name: "html-formhandler-moose"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-moose/"
description: "HTML::FormHandler::Moose – to add FormHandler sugar"
---

<p>HTML::FormHandler::Moose – to add FormHandler sugar</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>Enables the use of field specification sugar (has_field). Use this module instead of " use Moose; "</p><pre><code>   package MyApp::Form::Foo;
   use HTML::FormHandler::Moose;
   extends 'HTML::FormHandler';
   has_field 'username' =&gt; ( type =&gt; 'Text', ... );
   has_field 'something_else' =&gt; ( ... );
   no HTML::FormHandler::Moose;
   1;</code></pre><h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
