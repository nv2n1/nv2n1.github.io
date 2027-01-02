---
title: "Apache::Session::Browseable::MySQL(3)"
name: "apache-session-browseable-mysql"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-browseable-mysql/"
description: "Apache::Session::Browseable::MySQL – Add index and search methods to Apache::Session::MySQL"
---

<p>Apache::Session::Browseable::MySQL – Add index and search methods to Apache::Session::MySQL</p> <h2>SYNOPSIS</h2>
<p>Create table with columns for indexed fields. Example for Lemonldap::NG:</p><pre><code>  CREATE TABLE sessions (
      id varchar(64) not null primary key,
      a_session text,
      _whatToTrace text,
      _session_kind text,
      _utime bigint,
      ipAddr text
  );</code></pre><p>Add indexes:</p><pre><code>  CREATE INDEX uid1 ON sessions (_whatToTrace) USING BTREE;
  CREATE INDEX s1   ON sessions (_session_kind);
  CREATE INDEX u1   ON sessions (_utime);
  CREATE INDEX ip1  ON sessions (ipAddr) USING BTREE;</code></pre><p>Use it with Perl:</p><pre><code>  use Apache::Session::Browseable::MySQL;
  my $args = {
       DataSource =&gt; 'dbi:mysql:sessions',
       UserName   =&gt; $db_user,
       Password   =&gt; $db_pass,
       LockDataSource =&gt; 'dbi:mysql:sessions',
       LockUserName   =&gt; $db_user,
       LockPassword   =&gt; $db_pass,
       # Choose your browseable fileds
       Index          =&gt; 'uid mail',
  };
  
  # Use it like Apache::Session
  my %session;
  tie %session, 'Apache::Session::Browseable::MySQL', $id, $args;
  $session{uid} = 'me';
  $session{mail} = 'me@me.com';
  $session{unindexedField} = 'zz';
  untie %session;
  
  # Apache::Session::Browseable add some global class methods
  #
  # 1) search on a field (indexed or not)
  my $hash = Apache::Session::Browseable::MySQL-&gt;searchOn( $args, 'uid', 'me' );
  foreach my $id (keys %$hash) {
    print $id . ":" . $hash-&gt;{$id}-&gt;{mail} . "\n";
  }
  # 2) Parse all sessions
  # a. get all sessions
  my $hash = Apache::Session::Browseable::MySQL-&gt;get_key_from_all_sessions();
  # b. get some fields from all sessions
  my $hash = Apache::Session::Browseable::MySQL-&gt;get_key_from_all_sessions('uid', 'mail')
  # c. execute something with datas from each session :
  #    Example : get uid and mail if mail domain is
  my $hash = Apache::Session::Browseable::MySQL-&gt;get_key_from_all_sessions(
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
<p>Apache::Session::browseable provides some class methods to manipulate all sessions and add the capability to index some fields to make research faster.</p> <h2>SEE ALSO</h2>
<p>Apache::Session</p> <h2>COPYRIGHT AND LICENSE</h2>
<dl> 
<dt>2009-2025 by Xavier Guimard</dt> 
 
<dt>2013-2025 by Clément Oudot</dt> 
 
<dt>2019-2025 by Maxime Besson</dt> 
 
<dt>2013-2025 by Worteks</dt> 
 
<dt>2023-2025 by Linagora</dt> 

</dl>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.1 or, at your option, any later version of Perl 5 you may have available.</p>
