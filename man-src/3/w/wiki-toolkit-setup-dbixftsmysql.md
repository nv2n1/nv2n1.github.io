---
title: "Wiki::Toolkit::Setup::DBIxFTSMySQL(3)"
name: "wiki-toolkit-setup-dbixftsmysql"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wiki-toolkit-setup-dbixftsmysql/"
description: "Wiki::Toolkit::Setup::DBIxFTSMySQL – set up fulltext indexes for Wiki::Toolkit"
---

<p>Wiki::Toolkit::Setup::DBIxFTSMySQL – set up fulltext indexes for Wiki::Toolkit</p> <h2>SYNOPSIS</h2>
<pre><code>  use Wiki::Toolkit::Setup::DBIxFTSMySQL;
  Wiki::Toolkit::Setup::DBIxFTSMySQL::setup($dbname, $dbuser, $dbpass, $dbhost);</code></pre><p>Omit $dbhost if the database is local.</p><h2>DESCRIPTION</h2>
<p>Set up DBIx::FullTextSearch indexes for use with Wiki::Toolkit. Has only one function, &quot;setup&quot;, which takes as arguments <b>either</b> the database name, the username and the password <b>or</b> a database handle . The username must be able to create and drop tables in the database.</p>
<p>The $dbhost argument is optional -- omit it if the database is local.</p>
<p>Note that any pre-existing Wiki::Toolkit indexes stored in the database will be <i>cleared</i> by this function, so if you have existing data you probably want to use the &quot;store&quot; parameter to get it re-indexed.</p> <h2>AUTHOR</h2>
<p>Kake Pugh (kake@earth.li).</p> <h2>COPYRIGHT</h2>
<pre>     Copyright (C) 2002-2004 Kake Pugh.  All Rights Reserved.
</pre>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Wiki::Toolkit, Wiki::Toolkit::Setup::MySQL, DBIx::FullTextSearch</p>
