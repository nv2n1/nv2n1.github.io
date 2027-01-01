---
title: "HTML::FormHandler::Field::Password(3)"
name: "html-formhandler-field-password"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-field-password/"
description: "HTML::FormHandler::Field::Password – password field"
---

<p>HTML::FormHandler::Field::Password – password field</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>DESCRIPTION</h2>
<p>The password field has a default minimum length of 6, which can be easily changed:</p>

<pre>  has_field 'password' =&gt; ( type =&gt; 'Password', minlength =&gt; 7 );
</pre>
<p>It does not come with additional default checks, since password requirements vary so widely. There are a few constraints in the HTML::FormHandler::Types modules which could be used with this field: NoSpaces, WordChars, NotAllDigits. These constraints can be used in the field definitions 'apply':</p>

<pre>   use HTML::FormHandler::Types ('NoSpaces', 'WordChars', 'NotAllDigits' );
   ...
   has_field 'password' =&gt; ( type =&gt; 'Password',
          apply =&gt; [ NoSpaces, WordChars, NotAllDigits ],
   );
</pre>
<p>You can add your own constraints in addition, of course.</p>
<p>If a password field is not required, then the field will be marked 'noupdate', to prevent a null from being saved into the database.</p> <h3>ne_username</h3>
<p>Set this attribute to the name of your username field (default 'username') if you want to check that the password is not the same as the username. Does not check by default.</p> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
