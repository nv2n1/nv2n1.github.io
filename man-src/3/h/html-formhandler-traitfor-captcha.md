---
title: "HTML::FormHandler::TraitFor::Captcha(3)"
name: "html-formhandler-traitfor-captcha"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-traitfor-captcha/"
description: "HTML::FormHandler::TraitFor::Captcha – generate and validate captchas"
---

<p>HTML::FormHandler::TraitFor::Captcha – generate and validate captchas</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>A role to use in a form to implement a captcha field.</p><pre><code>   package MyApp::Form;
   use HTML::FormHandler::Moose;
   with 'HTML::FormHandler::TraitFor::Captcha';</code></pre><p>or</p><pre><code>   my $form = MyApp::Form-&gt;new( traits =&gt; ['HTML::FormHandler::TraitFor::Captcha'],
       ctx =&gt; $c );</code></pre><p>Needs a context object set in the form's 'ctx' attribute which has a session hashref in which to store a 'captcha' hashref, such as is provided by Catalyst session plugin.</p><h2>METHODS</h2> <h3>get_captcha</h3>
<p>Get a captcha stored in &quot;$form-&gt;ctx-&gt;{session}&quot;</p> <h2>set_captcha</h2>
<p>Set a captcha in &quot;$self-&gt;ctx-&gt;{session}&quot;</p> <h3>captcha_image_url</h3>
<p>Default is '/captcha/image'. Override in a form to change.</p>

<pre>   sub captcha_image_url { '/my/image/url/' }
</pre>
<p>Example of a Catalyst action to handle the image:</p>

<pre>    sub image : Local {
        my ( $self, $c ) = @_;
        my $captcha = $c-&gt;session-&gt;{captcha};
        $c-&gt;response-&gt;body($captcha-&gt;{image});
        $c-&gt;response-&gt;content_type('image/'. $captcha-&gt;{type});
        $c-&gt;res-&gt;headers-&gt;expires( time() );
        $c-&gt;res-&gt;headers-&gt;header( 'Last-Modified' =&gt; HTTP::Date::time2str );
        $c-&gt;res-&gt;headers-&gt;header( 'Pragma'        =&gt; 'no-cache' );
        $c-&gt;res-&gt;headers-&gt;header( 'Cache-Control' =&gt; 'no-cache' );
    }
</pre> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
