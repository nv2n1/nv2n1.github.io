---
title: "HTML::FormHandler::Field::PrimaryKey(3)"
name: "html-formhandler-field-primarykey"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-field-primarykey/"
description: "HTML::FormHandler::Field::PrimaryKey – primary key field"
---

<p>HTML::FormHandler::Field::PrimaryKey – primary key field</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>This field is for providing the primary key for Repeatable fields:</p><pre><code>   has_field 'addresses' =&gt; ( type =&gt; 'Repeatable' );
   has_field 'addresses.address_id' =&gt; ( type =&gt; 'PrimaryKey' );</code></pre><p>Do not use this field to hold the primary key of the form's main db object (item). That primary key is in the 'item_id' attribute.</p><h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
