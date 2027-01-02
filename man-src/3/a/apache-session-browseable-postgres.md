---
title: "Apache::Session::Browseable::Postgres(3)"
name: "apache-session-browseable-postgres"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-browseable-postgres/"
description: "Apache::Session::Browseable::Postgres – Add index and search methods to Apache::Session::Postgres"
---

<p>Apache::Session::Browseable::Postgres – Add index and search methods to Apache::Session::Postgres</p> <h2>SYNOPSIS</h2>
<p>Create table with columns for indexed fields. Example for Lemonldap::NG:</p><pre><code>  CREATE UNLOGGED TABLE sessions (
      id varchar(64) not null primary key,
      a_session text,
      _whatToTrace text,
      _session_kind text,
      _utime bigint,
      ipAddr varchar(64)
  );</code></pre><p>Add indexes:</p><pre><code>  CREATE INDEX uid1 ON sessions USING BTREE (_whatToTrace);
  CREATE INDEX s1   ON sessions (_session_kind);
  CREATE INDEX u1   ON sessions (_utime);
  CREATE INDEX ip1  ON sessions USING BTREE (ipAddr);</code></pre><p>Use it with Perl:</p><pre><code>  use Apache::Session::Browseable::Postgres;
  my $args = {
       DataSource =&gt; 'dbi:Pg:sessions',
       UserName   =&gt; $db_user,
       Password   =&gt; $db_pass,
       Commit     =&gt; 1,
       # Choose your browseable fileds
       Index      =&gt; '_whatToTrace _session_kind _utime iAddr',
  };
  
  # Use it like Apache::Session
  my %session;
  tie %session, 'Apache::Session::Browseable::Postgres', $id, $args;
  $session{uid} = 'me';
  $session{mail} = 'me@me.com';
  $session{unindexedField} = 'zz';
  untie %session;
  
  # Apache::Session::Browseable add some global class methods
  #
  # 1) search on a field (indexed or not)
  my $hash = Apache::Session::Browseable::Postgres-&gt;searchOn( $args, 'uid', 'me' );
  foreach my $id (keys %$hash) {
    print $id . ":" . $hash-&gt;{$id}-&gt;{mail} . "\n";
  }
  # 2) Parse all sessions
  # a. get all sessions
  my $hash = Apache::Session::Browseable::Postgres-&gt;get_key_from_all_sessions();
  # b. get some fields from all sessions
  my $hash = Apache::Session::Browseable::Postgres-&gt;get_key_from_all_sessions('uid', 'mail')
  # c. execute something with datas from each session :
  #    Example : get uid and mail if mail domain is
  my $hash = Apache::Session::Browseable::Postgres-&gt;get_key_from_all_sessions(
              sub {
                 my ( $session, $id ) = @_;
                 if ( $session-&gt;{mail} =~ /mydomain.com$/ ) {
                     return { $session-&gt;{uid}, $session-&gt;{mail} };
                 }
              }
  );
  foreach my $id (keys %$hash) {
    print $id . ":" . $hash-&gt;{$id}-&gt;{uid} . "=&gt;" . $hash-&gt;{$id}-&gt;{mail} . "\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>Apache::Session::Browseable provides some class methods to manipulate all sessions and add the capability to index some fields to make research faster.</p>
<p>Apache::Session::Browseable::Postgres implements it for PosqtgreSQL databases.</p> <h2>SEE ALSO</h2>
<p>&lt;http://lemonldap-ng.org&gt;, Apache::Session::Postgres</p> <h2>COPYRIGHT AND LICENSE</h2>
<dl> 
<dt>2009-2025 by Xavier Guimard</dt> 
 
<dt>2013-2025 by Clément Oudot</dt> 
 
<dt>2019-2025 by Maxime Besson</dt> 
 
<dt>2013-2025 by Worteks</dt> 
 
<dt>2023-2025 by Linagora</dt> 

</dl>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.1 or, at your option, any later version of Perl 5 you may have available.</p>
