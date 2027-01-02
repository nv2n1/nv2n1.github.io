---
title: "Apache::Session::Browseable::Redis(3)"
name: "apache-session-browseable-redis"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-browseable-redis/"
description: "Apache::Session::Browseable::Redis – Add index and search methods to Apache::Session::Redis"
---

<p>Apache::Session::Browseable::Redis – Add index and search methods to Apache::Session::Redis</p> <h2>SYNOPSIS</h2>
<pre><code>  use Apache::Session::Browseable::Redis;
  my $args = {
       server =&gt; '127.0.0.1:6379',
       # Select database (optional)
       #database =&gt; 0,
       # Use a persistent connection to the Redis server
       # (value is the connection cache key)
       # You'll probably also want to set
       # read_timeout, write_timeout, reconnect and every
       reuse =&gt; "myserver",
       # Choose your browseable fields
       Index          =&gt; 'uid mail',
       # Optional: set a Redis TTL on session keys (in seconds)
       # TTL =&gt; 86400,
  };
  
  # Use it like Apache::Session
  my %session;
  tie %session, 'Apache::Session::Browseable::Redis', $id, $args;
  $session{uid} = 'me';
  $session{mail} = 'me@me.com';
  $session{unindexedField} = 'zz';
  untie %session;
  
  # Apache::Session::Browseable add some global class methods
  #
  # 1) search on a field (indexed or not)
  my $hash = Apache::Session::Browseable::Redis-&gt;searchOn( $args, 'uid', 'me' );
  foreach my $id (keys %$hash) {
    print $id . ":" . $hash-&gt;{$id}-&gt;{mail} . "\n";
  }
  # 2) Parse all sessions
  # a. get all sessions
  my $hash = Apache::Session::Browseable::Redis-&gt;get_key_from_all_sessions($args);
  # b. get some fields from all sessions
  my $hash = Apache::Session::Browseable::Redis-&gt;get_key_from_all_sessions($args, 'uid', 'mail')
  # c. execute something with datas from each session :
  #    Example : get uid and mail if mail domain is
  my $hash = Apache::Session::Browseable::Redis-&gt;get_key_from_all_sessions(
              $args,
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
<p>Apache::Session::browseable provides some class methods to manipulate all sessions and add the capability to index some fields to make research faster.</p>
<p>This module use either Redis::Fast or Redis.</p> <h2>SEE ALSO</h2>
<p>Apache::Session</p> <h2>COPYRIGHT AND LICENSE</h2>
<dl> 
<dt>2009-2025 by Xavier Guimard</dt> 
 
<dt>2013-2025 by Clément Oudot</dt> 
 
<dt>2019-2025 by Maxime Besson</dt> 
 
<dt>2013-2025 by Worteks</dt> 
 
<dt>2023-2025-2025 by Linagora</dt> 

</dl>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.1 or, at your option, any later version of Perl 5 you may have available.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 366:</dt> 
<dd>Non-ASCII character seen before =encoding in 'Clément'. Assuming UTF-8</dd>
</dl>
