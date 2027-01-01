---
title: "HTML::FormHandler::Test(3)"
name: "html-formhandler-test"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-test/"
description: "HTML::FormHandler::Test – provides is_html method used in tests"
---

<p>HTML::FormHandler::Test – provides is_html method used in tests</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>Simple 'is_html' method for testing form rendering against an expected value without having to fuss with exactly matching newlines and spaces. Uses HTML::TreeBuilder, which uses HTML::Parser.</p><p>See numerous examples in the 't/render' directory.</p><pre><code>   use Test::More;
   use HTML::FormHandler::Test;
   use_ok('MyApp::Form::Basic');
   my $form = MyApp::Form::Basic-&gt;new;
   $form-&gt;process;
   my $expected = '&lt;form html&gt;';
   is_html( $form-&gt;render, $expected, 'form renders ok' );</code></pre><h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
