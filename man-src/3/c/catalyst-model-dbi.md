---
title: "Catalyst::Model::DBI(3)"
name: "catalyst-model-dbi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-model-dbi/"
description: "Catalyst::Model::DBI – DBI Model Class"
---

<p>Catalyst::Model::DBI – DBI Model Class</p> <h2>SYNOPSIS</h2>
<pre><code>  # use the helper to create a model for example
  perl script/myapp_create.pl model MyModel DBI dsn username password
  # lib/MyApp/Model/DBI.pm
  package MyApp::Model::DBI;
  use base 'Catalyst::Model::DBI';
  __PACKAGE__-&gt;config(
    dsn           =&gt; 'DBI:Pg:dbname=mydb;host=localhost',
    username      =&gt; 'pgsql',
    password      =&gt; '',
    options       =&gt; { AutoCommit =&gt; 1 },
    loglevel      =&gt; 1
  );
  1;
  # or load settings from a config file via Config::General for example
  # in your myapp.conf you could have
  name MyApp
  &lt;Model::MyModel&gt;
    dsn "DBI:Pg:dbname=mydb;host=localhost"
    username pgsql
    password ""
    &lt;options&gt;
      AutoCommit 1
    &lt;/options&gt;
    loglevel 1
  &lt;/Model&gt;
  # note that config settings always override Model settings
  # do something with $dbh inside a controller ...
  my $dbh = $c-&gt;model('MyModel')-&gt;dbh;
  # do something with $dbh inside a model ...
  my $dbh = $self-&gt;dbh;
  #do something with DBIx::Connector connection inside a controller ...
  my $connection = $c-&gt;model('MyModel')-&gt;connection;
  #do something with DBIx::Connector connection inside a model ...
  my $connection = $self-&gt;connection;</code></pre><h2>DESCRIPTION</h2>
<p>This is the &quot;DBI&quot; model class. It has been rewritten to use DBIx::Connector since it's internal code that deals with connection maintenance has already been ported into there. You now have two options for doing custom models with Catalyst. Either by using this model and any related modules as needed or by having your custom model decoupled from Catalyst and glued on using Catalyst::Model::Adaptor</p>
<p>Some general rules are as follows. If you do not wish to use DBIx::Connector directly or DBI and setup connections in your custom models or have glue models, then use this model. If you however need models that can be re-used outside of your application or simply wish to maintain connection code yourself outside of the Catalyst, then use Catalyst::Model::Adaptor which allows you to glue outside models into your Catalyst app.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>Initializes DBI connection</dd> 
<dt>$self-&gt;connection</dt> 
<dd>Returns the current DBIx::Connector connection handle.</dd> 
<dt>$self-&gt;dbh</dt> 
<dd>Returns the current database handle.</dd> 
<dt>$self-&gt;connect</dt> 
<dd>Connects to the database and returns the handle.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Catalyst, DBI, Catalyst::Model::Proxy, Catalyst::Model::DBI::SQL::Library</p> <h2>AUTHOR</h2>
<p>Alex Pavlovic, &quot;alex.pavlovic@taskforce-1.com&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005 - 2012 the Catalyst::Model::DBI &quot;AUTHOR&quot; as listed above.</p> <h2>LICENSE</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
