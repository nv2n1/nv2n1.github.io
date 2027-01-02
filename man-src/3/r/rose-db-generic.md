---
title: "Rose::DB::Generic(3)"
name: "rose-db-generic"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-generic/"
description: "Rose::DB::Generic – Generic driver class for Rose::DB."
---

<p>Rose::DB::Generic – Generic driver class for Rose::DB.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Rose::DB;
  Rose::DB-&gt;register_db(
    dsn      =&gt; 'dbi:SomeDB:...', # unknown driver
    username =&gt; 'devuser',
    password =&gt; 'mysecret',
  );
  Rose::DB-&gt;default_domain('development');
  Rose::DB-&gt;default_type('main');
  ...
  $db = Rose::DB-&gt;new; # $db is really a Rose::DB::Generic object
  ...</code></pre><h2>DESCRIPTION</h2>
<p>This is the subclass that Rose::DB blesses an object into (by default) when the driver specified in the registry entry is has no class name registered in the driver class map.</p>
<p>To maximize the chance that this class will work with an unsupported database, do the following.</p>
<ul> <li>Use a driver name that exactly matches the DBI &quot;DBD::...&quot; driver name. Even though Rose::DB drivers are case-insensitive, using the exact spelling and letter case will allow this generic Rose::DB driver to connect successfully.</li> <li>Specify the DSN explicitly rather than providing the pieces separately (host, database, port, etc.) and then relying upon this class to assemble them into DBI DSN. This class will assemble a DSN, but it may not be in the format that an unsupported driver expects.</li>
</ul>
<p>This class inherits from Rose::DB. See the Rose::DB documentation for information on the inherited methods.</p> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
