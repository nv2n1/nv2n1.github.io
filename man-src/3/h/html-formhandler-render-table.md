---
title: "HTML::FormHandler::Render::Table(3)"
name: "html-formhandler-render-table"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-render-table/"
description: "HTML::FormHandler::Render::Table – render a form with a table layout"
---

<p>HTML::FormHandler::Render::Table – render a form with a table layout</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>Include this role in a form:</p><pre><code>   package MyApp::Form::User;
   use Moose;
   with 'HTML::FormHandler::Render::Table';</code></pre><p>Use in a template:</p><pre><code>   [% form.render %]</code></pre><h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
