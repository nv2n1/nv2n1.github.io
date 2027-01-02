---
title: "Plack::Session::Store::DBI(3)"
name: "plack-session-store-dbi"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-session-store-dbi/"
description: "Plack::Session::Store::DBI – DBI-based session store"
---

<p>Plack::Session::Store::DBI – DBI-based session store</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::Builder;
  use Plack::Middleware::Session;
  use Plack::Session::Store::DBI;
  my $app = sub {
      return [ 200, [ 'Content-Type' =&gt; 'text/plain' ], [ 'Hello Foo' ] ];
  };
  builder {
      enable 'Session',
          store =&gt; Plack::Session::Store::DBI-&gt;new(
              dbh =&gt; DBI-&gt;connect( @connect_args )
          );
      $app;
  };
  # set get_dbh callback for ondemand
  builder {
      enable 'Session',
          store =&gt; Plack::Session::Store::DBI-&gt;new(
              get_dbh =&gt; sub { DBI-&gt;connect( @connect_args ) }
          );
      $app;
  };
  
  # with custom serializer/deserializer
  builder {
      enable 'Session',
          store =&gt; Plack::Session::Store::DBI-&gt;new(
              dbh =&gt; DBI-&gt;connect( @connect_args )
              # YAML takes its args in the opposite order
              serializer   =&gt; sub { YAML::DumpFile( reverse @_ ) },
              deserializer =&gt; sub { YAML::LoadFile( @_ ) },
          );
      $app;
  };
  # use custom session table name, session ID or data columns
  builder {
      enable 'Session',
          store =&gt; Plack::Session::Store::DBI-&gt;new(
              dbh         =&gt; DBI-&gt;connect( @connect_args ),
              table_name  =&gt; 'my_session_table',
              id_column   =&gt; 'session_id',
              data_column =&gt; 'data',
          );
      $app;
  };</code></pre><h2>DESCRIPTION</h2>
<p>This implements a DBI based storage for session data. By default it will use Storable and MIME::Base64 to serialize and deserialize the data, but this can be configured easily.</p>
<p>This is a subclass of Plack::Session::Store and implements its full interface.</p> <h2>SESSION TABLE SCHEMA</h2>
<p>Your session table must have at least the following schema structure:</p>

<pre>    CREATE TABLE sessions (
        id           CHAR(72) PRIMARY KEY,
        session_data TEXT
    );
</pre>
<p>Note that MySQL TEXT fields only store 64KB, so if your session data will exceed that size you'll want to move to MEDIUMTEXT, MEDIUMBLOB, or larger.</p>
<p>You can opt to specify alternative table names (using table_name), as well as alternative columns to use for session ID (id_column) and session data storage (data_column), especially useful if you're converting from an existing session mechanism.</p> <h2>EXTENDING</h2>
<p>Plack::Session::Store::DBI has built in functionality to allow for inheriting modules to set additional columns on each session row.</p>
<p>By overriding the additional_column_data function, you can return a hash of columns and values to set. The session data hashref will be passed to the overridden additional_column_data function as its only argument, so that you can use session data values as appropriate for any additional column data you would like to set.</p> <h2>AUTHORS</h2>
<p>Many aspects of this module were partially based upon Catalyst::Plugin::Session::Store::DBI</p>
<p>Daisuke Maki</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2009, 2010 Daisuke Maki &quot;&lt;daisuke@endeworks.jp&gt;&quot;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
