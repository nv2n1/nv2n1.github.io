---
title: "DBIx::Class::Schema::Loader::DBI(3)"
name: "dbix-class-schema-loader-dbi"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-schema-loader-dbi/"
description: "DBIx::Class::Schema::Loader::DBI – DBIx::Class::Schema::Loader DBI Implementation."
---

<p>DBIx::Class::Schema::Loader::DBI – DBIx::Class::Schema::Loader DBI Implementation.</p> <h2>SYNOPSIS</h2>
<pre><code>See DBIx::Class::Schema::Loader::Base</code></pre><h2>DESCRIPTION</h2>
<p>This is the base class for DBIx::Class::Schema::Loader::Base classes for DBI-based storage backends, and implements the common functionality between them.</p>
<p>See DBIx::Class::Schema::Loader::Base for the available options.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Overlays &quot;new&quot; in DBIx::Class::Schema::Loader::Base to do some DBI-specific things.</p> <h3>load</h3>
<p>We override &quot;load&quot; in DBIx::Class::Schema::Loader::Base here to hook in our localized settings for $dbh error handling.</p> <h2>SEE ALSO</h2>
<p>DBIx::Class::Schema::Loader</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in DBIx::Class::Schema::Loader.</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
