---
title: "HTML::FormHandler::Generator::DBIC(3)"
name: "html-formhandler-generator-dbic"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-generator-dbic/"
description: "HTML::FormHandler::Generator::DBIC – form generator for DBIC"
---

<p>HTML::FormHandler::Generator::DBIC – form generator for DBIC</p> <h2>VERSION</h2>
<p>version 0.29</p> <h2>SYNOPSIS</h2>
<pre><code>   dbci_form_generator --rs_name=Book --schema_name=BookDB::Schema::DB
            --db_dsn=dbi:SQLite:t/db/book.db &gt; BookForm.pm</code></pre><h2>DESCRIPTION</h2>
<p>Options:</p>

<pre>  rs_name       -- Resultset Name
  schema_name   -- Schema Name
  db_dsn        -- dsn connect info
  class_prefix  -- [OPTIONAL] Prefix for generated classes (Default: '')
  label         -- [OPTIONAL] Flag to toggle generation of form labels (Default: 0)
  label_column  -- [OPTIONAL] Flag to toggle generation of dummy form labels_columns for type: 'select' (Default: 0)
</pre>
<p>This package should be considered still experimental since the output, of the generated classes will be changed from time to time. This should not impact the main usage for this module that we had in mind, that is generating the initial version of a FormHandler form class, copying it to the project and modifying it.</p>
<p>This script is installed into the system with the rest of FormHandler.</p> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
