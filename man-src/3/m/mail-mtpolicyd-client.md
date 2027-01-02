---
title: "Mail::MtPolicyd::Client(3)"
name: "mail-mtpolicyd-client"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-client/"
description: "Mail::MtPolicyd::Client – a policyd client class"
---

<p>Mail::MtPolicyd::Client – a policyd client class</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>DESCRIPTION</h2>
<p>Client class to query a policyd server.</p> <h3>SYNOPSIS</h3>
<pre>  use Mail::MtPolicyd::Client;
  use Mail::MtPolicyd::Client::Request;
  my $client = Mail::MtPolicyd::Client-&gt;new(
    host =&gt; 'localhost:12345',
    keepalive =&gt; 1,
  );
  my $request = Mail::MtPolicyd::Client::Request-&gt;new(
    'client_address' =&gt; '192.168.0.1',
  );
  my $response = $client-&gt;request( $request );
  print $response-&gt;as_string;
</pre> <h3>METHODS</h3>
<dl> 
<dt>request ( $request )</dt> 
<dd>Will send a Mail::MtPolicyd::Client::Request to the remote host and return a Mail::MtPolicyd::Client::Response.</dd>
</dl> <h3>ATTRIBUTES</h3>
<dl> 
<dt>socket_path (default: undef)</dt> 
<dd>Path of a socket of the policyd server. <p>If defined this socket will be used instead of a tcp connection.</p> </dd> 
<dt>host (default: localhost:12345)</dt> 
<dd>Remote address/port of the policyd server.</dd> 
<dt>keepalive (default: 0)</dt> 
<dd>Keep connection open for multiple requests.</dd>
</dl> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
