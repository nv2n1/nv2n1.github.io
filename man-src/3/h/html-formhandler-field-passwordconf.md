---
title: "HTML::FormHandler::Field::PasswordConf(3)"
name: "html-formhandler-field-passwordconf"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-field-passwordconf/"
description: "HTML::FormHandler::Field::PasswordConf – password confirmation"
---

<p>HTML::FormHandler::Field::PasswordConf – password confirmation</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>DESCRIPTION</h2>
<p>This field needs to be declared after the related Password field (or more precisely it needs to come after the Password field in the list returned by the &quot;fields&quot; in HTML::FormHandler method).</p> <h3>password_field</h3>
<p>Set this attribute to the name of your password field (default 'password')</p>
<p>Customize error message 'pass_conf_not_matched' or 'required'</p>

<pre>    has_field '_password' =&gt; ( type =&gt; 'PasswordConf',
         messages =&gt; { required =&gt; 'You must enter the password a second time' },
    );
</pre> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
