---
title: "HTML::FormHandler::Field::Captcha(3)"
name: "html-formhandler-field-captcha"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-field-captcha/"
description: "HTML::FormHandler::Field::Captcha – captcha field with GD::SecurityImage"
---

<p>HTML::FormHandler::Field::Captcha – captcha field with GD::SecurityImage</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>A Captcha class using GD::SecurityImage. Requires that three methods be available from a form object:</p><pre><code>  $self-&gt;form-&gt;get_captcha;
  $self-&gt;form-&gt;set_captcha;</code></pre><p>Using Catalyst and the Catalyst session plugin this field can be used in a form by using HTML::FormHandler::TraitFor::Captcha.</p><pre><code>   package MyApp::Form::Post;
   use HTML::FormHandler::Moose;
   with 'HTML::FormHandler::TraitFor::Captcha';</code></pre><p>You can set the following attributes on the 'captcha' field:</p><pre><code>   height, width, scramble, lines, gd_font</code></pre><p>Example:</p><pre><code>   has 'captcha' =&gt; ( height =&gt; '24', width =&gt; '70' );</code></pre><h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
