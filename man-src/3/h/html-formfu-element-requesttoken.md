---
title: "HTML::FormFu::Element::RequestToken(3)"
name: "html-formfu-element-requesttoken"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-element-requesttoken/"
description: "HTML::FormFu::Element::RequestToken – Hidden text field which contains a unique token"
---

<p>HTML::FormFu::Element::RequestToken</p> <h2>VERSION</h2>
<p>version 2.04</p> <h2>SYNOPSIS</h2>
<pre><code>  my $e = $form-&gt;element( { type =&gt; 'Token' } );
  my $p = $form-&gt;element( { plugin =&gt; 'Token' } );</code></pre><h2>DESCRIPTION</h2>
<p>This field can prevent CSRF attacks. It contains a random token. After submission the token is checked with the token which is stored in the session of the current user. See &quot;request_token_enable&quot; in Catalyst::Controller::HTML::FormFu for a convenient way how to use it.</p> <h2>NAME</h2>
<p>HTML::FormFu::Element::RequestToken - Hidden text field which contains a unique token</p> <h2>ATTRIBUTES</h2> <h3>context</h3>
<p>Value of the stash key for the Catalyst context object ($c). Defaults to &quot;context&quot;.</p> <h3>expiration_time</h3>
<p>Time to life for a token in seconds. Defaults to 3600.</p> <h3>session_key</h3>
<p>Session key which is used to store the tokens. Defaults to &quot;__token&quot;.</p> <h3>limit</h3>
<p>Limit the number of tokens which are kept in the session. Defaults to 20.</p> <h3>constraints</h3>
<p>Defaults to HTML::FormFu::Constraint::RequestToken and HTML::FormFu::Constraint::Required.</p> <h3>message</h3>
<p>Set the error message.</p> <h2>METHODS</h2> <h3>expire_token</h3>
<p>This method looks in the session for expired tokens and removes them.</p> <h3>get_token</h3>
<p>Generates a new token and stores it in the stash.</p> <h3>verify_token</h3>
<p>Checks whether a given token is already in the session. Returns 1 if it exists, 0 otherwise.</p> <h2>SEE ALSO</h2>
<p>Catalyst::Controller::HTML::FormFu, HTML::FormFu::Plugin::RequestToken, HTML::FormFu::Constraint::RequestToken</p>
<p>HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Moritz Onken, &quot;onken@houseofdesign.de&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHORS</h2>
<ul> <li>Carl Franks &lt;cpan@fireartist.com&gt;</li> <li>Nigel Metheringham &lt;nigelm@cpan.org&gt;</li> <li>Dean Hamstead &lt;dean@bytefoundry.com.au&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007-2018 by Carl Franks / Nigel Metheringham / Dean Hamstead.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
