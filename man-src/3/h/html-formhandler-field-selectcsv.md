---
title: "HTML::FormHandler::Field::SelectCSV(3)"
name: "html-formhandler-field-selectcsv"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-field-selectcsv/"
description: "HTML::FormHandler::Field::SelectCSV"
---

<p>HTML::FormHandler::Field::SelectCSV – Multiple select field from CSV value</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>A multiple select field for comma-separated values in the database. It expects database values like: '1,5,7'. The string will be inflated into an arrayref for validation and form filling, and will be deflated into a comma-separated string in the output value.</p><p>This field is useful for MySQL 'set' columns.</p><h2>NAME</h2>
<p>HTML::FormHandler::Field::SelectCSV</p> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
