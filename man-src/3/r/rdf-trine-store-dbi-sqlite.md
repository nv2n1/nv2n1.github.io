---
title: "RDF::Trine::Store::DBI::SQLite(3)"
name: "rdf-trine-store-dbi-sqlite"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-store-dbi-sqlite/"
description: "RDF::Trine::Store::DBI::SQLite – SQLite subclass of DBI store"
---

<p>RDF::Trine::Store::DBI::SQLite – SQLite subclass of DBI store</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Store::DBI::SQLite version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code>    use RDF::Trine::Store::DBI::SQLite;
    my $store = RDF::Trine::Store-&gt;new({
                                         storetype =&gt; 'DBI',
                                         name      =&gt; 'test',
                                         dsn       =&gt; "dbi:SQLite:dbname=test.db",
                                         username  =&gt; '',
                                         password  =&gt; ''
                                       });</code></pre><h2>CHANGES IN VERSION 1.014</h2>
<p>The schema used to encode RDF data in SQLite changed in RDF::Trine version 1.014 to fix a bug that was causing data loss. This change is not backwards compatible, and is not compatible with the shared schema used by the other database backends supported by RDF::Trine (PostgreSQL and MySQL).</p>
<p>To exchange data between SQLite and other databases, the data will require export to an RDF serialization and re-import to the new database.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::Store::DBI class.</p>
<dl> 
<dt>&quot;new_with_config ( \%config )&quot;</dt> 
<dd>Returns a new RDF::Trine::Store object based on the supplied configuration hashref.</dd> 
<dt>&quot;init&quot;</dt> 
<dd>Creates the necessary tables in the underlying database.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
