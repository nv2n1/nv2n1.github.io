---
title: "xgettextdbi(1)"
name: "xgettextdbi"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xgettextdbi/"
description: "xgettextdbi – Fetch values for translation from a database"
---

<p>xgettextdbi – Fetch values for translation from a database</p> <h2>SYNOPSIS</h2>
<pre><code>    % xgettextdbi [OPTIONS]
    
    INPUT OPTIONS:
    --dsn      the database DSN
    --username your username
    --password your password
    --query    the SQL query to select the column you would like translated
    
    OUTPUT OPTIONS:
    -d, --default-domain Use $NAME.po for output, instead of messages.po
    -o, --output         PO file name to be written or incrementally
                         updated (use "-" for STDOUT)
    -p, --output-dir     Output files will be placed in this directory</code></pre><h2>DESCRIPTION</h2>
<p>Grabs values from a database;</p> <h2>AUTHOR</h2>
<dl> 
<dt>•</dt> 
<dd>Brian Cassidy &lt;bricas@cpan.org&gt;</dd>
</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2006 by Brian Cassidy</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>xgettext</dd>
</dl>
