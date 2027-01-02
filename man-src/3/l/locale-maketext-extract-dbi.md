---
title: "Locale::Maketext::Extract::DBI(3)"
name: "locale-maketext-extract-dbi"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-maketext-extract-dbi/"
description: "Locale::Maketext::Extract::DBI – Extract translation keys from a database"
---

<p>Locale::Maketext::Extract::DBI – Extract translation keys from a database</p> <h2>SYNOPSIS</h2>
<pre><code>    my $extractor = Locale::Maketext::Extract::DBI-&gt;new;
    $extract-&gt;extract( %options );</code></pre><h2>DESCRIPTION</h2>
<p>This module extracts translation keys from a database table.</p> <h2>METHODS</h2> <h3>new( )</h3>
<p>Creates a new &quot;Locale::Maketext::Extract::DBI&quot; instance.</p> <h3>extract( %options )</h3>
<p>The main method for extraction. Take a list of options to pass to &quot;Locale::Maketext::Extract&quot; and &quot;extract_dbi&quot;.</p> <h3>extract_dbi( $extractor, %options )</h3>
<p>Connects to the database, runs the query and stuffs the results in to the $extractor.</p> <h2>AUTHOR</h2>
<dl> 
<dt>•</dt> 
<dd>Brian Cassidy &lt;bricas@cpan.org&gt;</dd>
</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2006 by Brian Cassidy</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Locale::Maketext::Extract</dd>
</dl>
