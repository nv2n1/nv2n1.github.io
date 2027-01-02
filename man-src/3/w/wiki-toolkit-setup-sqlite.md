---
title: "Wiki::Toolkit::Setup::SQLite(3)"
name: "wiki-toolkit-setup-sqlite"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wiki-toolkit-setup-sqlite/"
description: "Wiki::Toolkit::Setup::SQLite – Set up tables for a Wiki::Toolkit store in a SQLite database."
---

<p>Wiki::Toolkit::Setup::SQLite – Set up tables for a Wiki::Toolkit store in a SQLite database.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Wiki::Toolkit::Setup::SQLite;
  Wiki::Toolkit::Setup::SQLite::setup( $dbfile );</code></pre><h2>DESCRIPTION</h2>
<p>Set up a SQLite database for use as a Wiki::Toolkit store.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>setup</b></dt> 
<dd> <pre>  use Wiki::Toolkit::Setup::SQLite;
  Wiki::Toolkit::Setup::SQLite::setup( $filename );
    </pre> <p>or</p>  <pre>  Wiki::Toolkit::Setup::SQLite::setup( $dbh );
    </pre> <p>Takes one argument - <b>either</b> the name of the file that the SQLite database is stored in <b>or</b> an active database handle.</p> <p><b>NOTE:</b> If a table that the module wants to create already exists, &quot;setup&quot; will leave it alone. This means that you can safely run this on an existing Wiki::Toolkit database to bring the schema up to date with the current Wiki::Toolkit version. If you wish to completely start again with a fresh database, run &quot;cleardb&quot; first.</p> <p>An optional second argument may be passed specifying the schema version to use; this is <b>ONLY</b> intended to be used during unit testing and should not normally be specified.</p> </dd> 
<dt><b>cleardb</b></dt> 
<dd> <pre>  use Wiki::Toolkit::Setup::SQLite;
  # Clear out all Wiki::Toolkit tables from the database.
  Wiki::Toolkit::Setup::SQLite::cleardb( $filename );
    </pre> <p>or</p>  <pre>  Wiki::Toolkit::Setup::SQLite::cleardb( $dbh );
    </pre> <p>Takes one argument - <b>either</b> the name of the file that the SQLite database is stored in <b>or</b> an active database handle.</p> <p>Clears out all Wiki::Toolkit store tables from the database. <b>NOTE</b> that this will lose all your data; you probably only want to use this for testing purposes or if you really screwed up somewhere. Note also that it doesn't touch any Wiki::Toolkit search backend tables; if you have any of those in the same or a different database see Wiki::Toolkit::Setup::DBIxFTS or Wiki::Toolkit::Setup::SII, depending on which search backend you're using.</p> </dd>
</dl> <h2>ALTERNATIVE CALLING SYNTAX</h2>
<p>As requested by Podmaster. Instead of passing arguments to the methods as</p>

<pre>  ($filename)
</pre>
<p>you can pass them as</p>

<pre>  ( { dbname =&gt; $filename } )
</pre>
<p>or indeed</p>

<pre>  ( { dbh =&gt; $dbh } )
</pre>
<p>Note that's a hashref, not a hash.</p> <h2>AUTHOR</h2>
<p>Kake Pugh (kake@earth.li).</p> <h2>COPYRIGHT</h2>
<pre>     Copyright (C) 2002-2004 Kake Pugh.  All Rights Reserved.
     Copyright (C) 2006-2009 the Wiki::Toolkit team. All Rights Reserved.
</pre>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Wiki::Toolkit, Wiki::Toolkit::Setup::DBIxFTS, Wiki::Toolkit::Setup::SII</p>
