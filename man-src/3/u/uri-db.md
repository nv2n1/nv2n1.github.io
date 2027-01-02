---
title: "URI::db(3)"
name: "uri-db"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-db/"
description: "URI::db – Database URIs"
---

<p>URI::db - Database URIs</p> <h2>Synopsis</h2>
<pre><code>  use URI;
  my $db_uri = URI-&gt;new('db:pg://user@localhost');
  my $pg_uri = URI-&gt;new('postgres://example.com/template1');
  my $sl_uri = URI-&gt;new('sqlite:/var/db/widgets.db');</code></pre><h2>Description</h2>
<p>This class provides support for database URIs. They're inspired by JDBC URIs &lt;http://docs.oracle.com/cd/B14117_01/java.101/b10979/urls.htm#BEIJFHHB&gt; and PostgreSQL URIs &lt;http://www.postgresql.org/docs/9.3/static/libpq-connect.html#LIBPQ-CONNSTRING&gt;, though they're a bit more formal. The specification for their format is documented in <i>README.md</i> &lt;https:/github.com/theory/db-uri/&gt;.</p>
<p><b>Warning:</b> This is an alpha release. I will do my best to preserve functionality going forward, especially as Sqitch uses this module. However, as the database URI specification moves forward, changes <i>may</i> require backwards-incompatible changes. Caveat Hackor.</p>
<p><i>Format</i></p>
<p>A database URI is made up of these parts:</p>

<pre>  db:engine:[//[user[:password]@][host][:port]/][dbname][?params][#fragment]
</pre>
<dl> 
<dt>&quot;db&quot;</dt> 
<dd>The literal string &quot;db&quot; is the scheme that defines a database URI. Optional for well-known engines.</dd> 
<dt>&quot;engine&quot;</dt> 
<dd>A string identifying the database engine.</dd> 
<dt>&quot;user&quot;</dt> 
<dd>The user name to use when connecting to the database.</dd> 
<dt>&quot;password&quot;</dt> 
<dd>The password to use when connecting to the database.</dd> 
<dt>&quot;host&quot;</dt> 
<dd>The host address to connect to.</dd> 
<dt>&quot;port&quot;</dt> 
<dd>The network port to connect to.</dd> 
<dt>&quot;dbname&quot;</dt> 
<dd>The name of the database. For some engines, this will be a file name, in which case it may be a complete or local path, as appropriate.</dd> 
<dt>&quot;params&quot;</dt> 
<dd>A URI-standard GET query string representing additional parameters to be passed to the engine.</dd> 
<dt>&quot;fragment&quot;</dt> 
<dd>Identifies a database part, such as a table or view.</dd>
</dl>
<p><i>Examples</i></p>
<p>Some examples:</p>
<ul> <li>&quot;db:sqlite&quot;</li> <li>&quot;db:sqlite:dbname&quot;</li> <li>&quot;db:sqlite:/path/to/some.db&quot;</li> <li>&quot;sqlite:../relative.db&quot;</li> <li>&quot;db:firebird://localhost/%2Fpath/to/some.db&quot;</li> <li>&quot;db:firebird://localhost//path/to/some.db&quot;</li> <li>&quot;firebird://localhost/relative.db&quot;</li> <li>&quot;db:pg://&quot;</li> <li>&quot;db:pg://localhost&quot;</li> <li>&quot;db:pg://localhost:5433&quot;</li> <li>&quot;db:pg://localhost/mydb&quot;</li> <li>&quot;db:pg://user@localhost&quot;</li> <li>&quot;db:pg://user:secret@/mydb&quot;</li> <li>&quot;pg:///mydb&quot;</li> <li>&quot;pg://other@localhost/otherdb?connect_timeout=10&amp;application_name=myapp&quot;</li> <li>&quot;db://localhost/mydb&quot;</li> <li>&quot;db:unknown://example.com/mydb&quot;</li>
</ul> <h2>Interface</h2>
<p>The following differences exist compared to the &quot;URI&quot; class interface:</p> <h3>Class Method</h3>
<p><i>&quot;default_port&quot;</i><i></i></p>
<p>Returns the default port for the engine. This is a class method value defined by each recognized URI engine.</p> <h3>Constructors</h3>
<p><i>&quot;new&quot;</i><i></i></p>

<pre>  my $uri = URI::db-&gt;new($string);
  my $uri = URI::db-&gt;new($string, $base);
</pre>
<p>Always returns a URI::db object. $base may be another URI object or string. Unlike in URI's new(), the scheme will always be applied to the URI if it does not already have one.</p> <h3>Accessors</h3>
<p><i>&quot;scheme&quot;</i><i></i></p>

<pre>  my $scheme = $uri-&gt;scheme;
  $uri-&gt;scheme( $new_scheme );
</pre>
<p>Gets or sets the scheme part of the URI. For &quot;db:&quot; URIs, the scheme cannot be changed to any value other than &quot;db&quot; (or any case variation thereof). For non-&quot;db:&quot; URIs, the scheme may be changed to any value, though the URI object may no longer be a database URI.</p>
<p><i>&quot;engine&quot;</i><i></i></p>

<pre>  my $engine = $uri-&gt;engine;
  $uri-&gt;engine( $new_engine );
</pre>
<p>Gets or sets the engine part of the URI, which may be any valid URI scheme value, though recognized engines provide additional context, such as the default_port() and a driver-specific dbi_dsn().</p>
<p>If called with an argument, it updates the engine, possibly changing the class of the URI, and returns the old engine value.</p>
<p><i>&quot;canonical_engine&quot;</i><i></i></p>

<pre>  my $canonical_engine = $uri-&gt;canonical_engine;
</pre>
<p>Returns the canonical engine. A number of engine names are aliases for other engines. This method will return the non-aliased engine name. For example, the &quot;postgres&quot; engine will return the canonical engine &quot;pg&quot;, the &quot;sqlite3&quot; returns the canonical engine &quot;sqlite&quot;, and &quot;maria&quot; returns the canonical engine &quot;mysql&quot;.</p>
<p><i>&quot;dbname&quot;</i><i></i></p>

<pre>  my $dbname = $uri-&gt;dbname;
  $uri-&gt;dbname( $new_dbname );
</pre>
<p>Gets or sets the name of the database. If called with an argument, the path will also be updated.</p>
<p><i>&quot;host&quot;</i><i></i></p>

<pre>  my $host = $uri-&gt;host;
  $uri-&gt;host( $new_host );
</pre>
<p>Gets or sets the host to connect to.</p>
<p><i>&quot;port&quot;</i><i></i></p>

<pre>  my $port = $uri-&gt;port;
  $uri-&gt;port( $new_port );
</pre>
<p>Gets or sets the port to connect to.</p>
<p><i>&quot;user&quot;</i><i></i></p>

<pre>  my $user = $uri-&gt;user;
  $uri-&gt;user( $new_user );
</pre>
<p>Gets or sets the user name.</p>
<p><i>&quot;password&quot;</i><i></i></p>

<pre>  my $password = $uri-&gt;password;
  $uri-&gt;password( $new_password );
</pre>
<p>Gets or sets the password.</p>
<p><i>&quot;uri&quot;</i><i></i></p>
<p>Returns the underlying engine URI. For URIs starting with &quot;db:&quot;, this will be the URI that follows. For database URIs without &quot;db:&quot;, the URI itself will be returned.</p> <h3>Instance Methods</h3>
<p><i>&quot;has_recognized_engine&quot;</i><i></i></p>

<pre>  my $has_recognized_engine = $uri-&gt;has_recognized_engine;
</pre>
<p>Returns true if the engine is recognized by URI::db, and false if it is not. A recognized engine is simply one that inherits from &quot;URI::_db&quot;.</p>
<p><i>&quot;query_params&quot;</i><i></i></p>

<pre>  my @params = $uri-&gt;query_params;
</pre>
<p>Returns a list of key/value pairs representing all query parameters. Parameters specified more than once will be returned more than once, so avoid assigning to a hash. If you want a hash, use URI::QueryParam's query_from_hash(), where duplicate keys lead to an array of values for that key:</p>

<pre>  use URI::QueryParam;
  my $params = $uri-&gt;query_form_hash;
</pre>
<p><i>&quot;dbi_driver&quot;</i><i></i></p>

<pre>  if ( my $driver = $uri-&gt;dbi_driver ) {
      eval &quot;require DBD::$driver&quot; or die;
  }
</pre>
<p>Returns a string representing the DBI driver name for the database engine, if one is known. Returns &quot;undef&quot; if no driver is known.</p>
<p><i>&quot;dbi_dsn&quot;</i><i></i></p>

<pre>  DBI-&gt;connect( $uri-&gt;dbi_dsn, $uri-&gt;user, $uri-&gt;password );
</pre>
<p>Returns a DBI DSN appropriate for use in a call to &quot;DBI-&gt;connect&quot;. The attributes will usually be pulled from the URI host name, port, and database name, as well as the query parameters. If no driver is known for the URI, the &quot;dbi:$driver:&quot; part of the DSN will be omitted, in which case you can use the $DBI_DRIVER environment variable to identify an appropriate driver. If the URI supports multiple drivers, pass the name of the one you want to dbi_dsn(). Currently only URI::myssql supports alternate drivers, ADO, ODBC, or Sybase. Otherwise, each database URI does its best to create a valid DBI DSN. Some examples:</p>

<pre>  | URI                                  | DSN                                              |
  |--------------------------------------+--------------------------------------------------|
  | db:pg:try                            | dbi:Pg:dbname=try                                |
  | db:mysql://localhost:33/foo          | dbi:MariaDB:host=localhost;port=33;database=foo    |
  | db:db2://localhost:33/foo            | dbi:DB2:HOSTNAME=localhost;PORT=33;DATABASE=foo  |
  | db:vertica:dbadmin                   | dbi:ODBC:DSN=dbadmin                             |
  | db:mssql://foo.com/pubs?Driver=MSSQL | dbi:ODBC:Host=foo.com;Database=pubs;Driver=MSSQL |
</pre>
<p><i>&quot;dbi_params&quot;</i><i></i></p>

<pre>  my @params = $uri-&gt;dbi_params;
</pre>
<p>Returns a list of key/value pairs used as parameters in the DBI DSN, including query parameters. Parameters specified more than once will be returned more than once, so avoid assigning to a hash.</p>
<p><i>&quot;abs&quot;</i><i></i></p>

<pre>  my $abs = $uri-&gt;abs( $base_uri );
</pre>
<p>For &quot;db:&quot; URIs, simply returns the URI::db object itself. For Non-&quot;db:&quot; URIs, the behavior is the same as for URI including respect for $URI::ABS_ALLOW_RELATIVE_SCHEME.</p>
<p><i>&quot;rel&quot;</i><i></i></p>

<pre>  my $rel = $uri-&gt;rel( $base_uri );
</pre>
<p>For &quot;db:&quot; URIs, simply returns the URI::db object itself. For Non-&quot;db:&quot; URIs, the behavior is the same as for URI.</p>
<p><i>&quot;canonical&quot;</i><i></i></p>

<pre>  my $canonical_uri = $uri-&gt;canonical;
</pre>
<p>Returns a normalized version of the URI. This behavior is the same for other URIs, except that the engine will be replaced with the value of &quot;canonical_engine&quot; if it is not already the canonical engine.</p> <h2>Support</h2>
<p>This module is stored in an open GitHub repository &lt;https://github.com/theory/uri-db/&gt;. Feel free to fork and contribute!</p>
<p>Please file bug reports via GitHub Issues &lt;https://github.com/theory/uri-db/issues/&gt; or by sending mail to bug-URI-db@rt.cpan.org &lt;mailto:bug-URI-db@rt.cpan.org&gt;.</p> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>Copyright and License</h2>
<p>Copyright (c) 2013-2023 David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
