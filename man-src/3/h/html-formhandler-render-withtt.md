---
title: "HTML::FormHandler::Render::WithTT(3)"
name: "html-formhandler-render-withtt"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-render-withtt/"
description: "HTML::FormHandler::Render::WithTT – tt rendering"
---

<p>HTML::FormHandler::Render::WithTT – tt rendering</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>A rendering role for HTML::FormHandler that allows rendering using Template::Toolkit</p><pre><code>   package MyApp::Form;
   use HTML::FormHandler::Moose;
   extends 'HTML::FormHandler';
   with 'HTML::FormHandler::Render::WithTT';
   sub build_tt_template { 'user_form.tt' }
   sub build_tt_include_path { ['root/templates'] }
   ....&lt; define form &gt;....
   my $form = MyApp::Form-&gt;new(
   $form-&gt;tt_render;</code></pre><p>If you want to render with TT, you don't need this role. Just use one of the TT form templates provided, form.tt or form_in_one.tt. If you use this role to render, you are using two different TT engines, with different sets of variables, etc, which doesn't make much sense.</p><p>This is mainly useful as a testing aid and an example of using the sample templates.</p><h2>DESCRIPTION</h2>
<p>Uses 'tt_render' instead of 'render' to allow using both TT templates and the built-in rendering.</p> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
