---
title: "Wiki::Toolkit::Setup::Pg(3)"
name: "wiki-toolkit-setup-pg"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wiki-toolkit-setup-pg/"
description: "Wiki::Toolkit::Setup::Pg – Set up tables for a Wiki::Toolkit store in a Postgres database."
---

<p>Wiki::Toolkit::Setup::Pg – Set up tables for a Wiki::Toolkit store in a Postgres database.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Wiki::Toolkit::Setup::Pg;
  Wiki::Toolkit::Setup::Pg::setup($dbname, $dbuser, $dbpass, $dbhost);</code></pre><p>Omit $dbhost if the database is local.</p><h2>DESCRIPTION</h2>
<p>Set up a Postgres database for use as a Wiki::Toolkit store.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>setup</b></dt> 
<dd> <pre>  use Wiki::Toolkit::Setup::Pg;
  Wiki::Toolkit::Setup::Pg::setup($dbname, $dbuser, $dbpass, $dbhost);
    </pre> <p>or</p>  <pre>  Wiki::Toolkit::Setup::Pg::setup( $dbh );
    </pre> <p>You can either provide an active database handle $dbh or connection parameters.</p> <p>If you provide connection parameters the following arguments are mandatory -- the database name, the username and the password. The username must be able to create and drop tables in the database.</p> <p>The $dbhost argument is optional -- omit it if the database is local.</p> <p><b>NOTE:</b> If a table that the module wants to create already exists, &quot;setup&quot; will leave it alone. This means that you can safely run this on an existing Wiki::Toolkit database to bring the schema up to date with the current Wiki::Toolkit version. If you wish to completely start again with a fresh database, run &quot;cleardb&quot; first.</p> </dd> 
<dt><b>cleardb</b></dt> 
<dd> <pre>  use Wiki::Toolkit::Setup::Pg;
  # Clear out all Wiki::Toolkit tables from the database.
  Wiki::Toolkit::Setup::Pg::cleardb($dbname, $dbuser, $dbpass, $dbhost);
    </pre> <p>or</p>  <pre>  Wiki::Toolkit::Setup::Pg::cleardb( $dbh );
    </pre> <p>You can either provide an active database handle $dbh or connection parameters.</p> <p>If you provide connection parameters the following arguments are mandatory -- the database name, the username and the password. The username must be able to drop tables in the database.</p> <p>The $dbhost argument is optional -- omit it if the database is local.</p> <p>Clears out all Wiki::Toolkit store tables from the database. <b>NOTE</b> that this will lose all your data; you probably only want to use this for testing purposes or if you really screwed up somewhere. Note also that it doesn't touch any Wiki::Toolkit search backend tables; if you have any of those in the same or a different database see Wiki::Toolkit::Setup::DBIxFTS or Wiki::Toolkit::Setup::SII, depending on which search backend you're using.</p> </dd>
</dl> <h2>ALTERNATIVE CALLING SYNTAX</h2>
<p>As requested by Podmaster. Instead of passing arguments to the methods as</p>

<pre>  ($dbname, $dbuser, $dbpass, $dbhost)
</pre>
<p>you can pass them as</p>

<pre>  ( { dbname =&gt; $dbname,
      dbuser =&gt; $dbuser,
      dbpass =&gt; $dbpass,
      dbhost =&gt; $dbhost
    }
  )
</pre>
<p>or indeed as</p>

<pre>  ( { dbh =&gt; $dbh } )
</pre>
<p>Note that's a hashref, not a hash.</p> <h2>AUTHOR</h2>
<p>Kake Pugh (kake@earth.li).</p> <h2>COPYRIGHT</h2>
<pre>     Copyright (C) 2002-2004 Kake Pugh.  All Rights Reserved.
     Copyright (C) 2006-2008 the Wiki::Toolkit team. All Rights Reserved.
</pre>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Wiki::Toolkit, Wiki::Toolkit::Setup::DBIxFTS, Wiki::Toolkit::Setup::SII</p>
