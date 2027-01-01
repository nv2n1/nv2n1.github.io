---
title: "HTML::FormHandler::Field::Email(3)"
name: "html-formhandler-field-email"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-field-email/"
description: "HTML::FormHandler::Field::Email – validates email using Email::Valid"
---

<p>HTML::FormHandler::Field::Email – validates email using Email::Valid</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>DESCRIPTION</h2>
<p>Validates that the input looks like an email address using Email::Valid. Widget type is 'text'.</p>
<p>If form has 'is_html5' flag active it will render &lt;input type=&quot;email&quot; ... /&gt; instead of type=&quot;text&quot;</p>
<p>This field has an 'email_valid_params' attribute that accepts a hash reference of extra values passed to &quot;address&quot; in Email::Valid when validating email addresses.</p>
<p>If you want to preserve the case of the email address, set the 'preserve_case' attribute.</p> <h2>DEPENDENCIES</h2>
<p>Email::Valid</p> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
