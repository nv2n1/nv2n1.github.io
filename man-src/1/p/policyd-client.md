---
title: "policyd-client(1)"
name: "policyd-client"
section: "1"
letter: "p"
url: "/docs/linux/man/1-policyd-client/"
description: "policyd-client – commandline client to query a policyd server"
---

<p>policyd-client – commandline client to query a policyd server</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>DESCRIPTION</h2>
<p>policyd-client is a rudimentary tool to query a policy server from the command line. It will generate the instance and request fields all other fields must be specified on stdin and the request is completed by a blank line.</p> <h2>USAGE</h2>
<pre>  policyd-client [-?hhksv] [long options...]
        -h -? --usage --help  Prints this usage information.
        -h --host            host:port of a policyd
        -s --socket_path     path to a socket of a policyd
        -k --keepalive       use connection keepalive?
        -v --verbose         be verbose, print input/output to STDERR
</pre> <h2>EXAMPLE</h2>
<pre>  $ policyd-client -v -h localhost:12347
  client_address=212.178.212.218
  &gt;&gt; request=smtpd_access_policy
  &gt;&gt; instance=0.133885340838791
  &gt;&gt; client_address=212.178.212.218
  &gt;&gt;
  &lt;&lt; action=reject IP is blacklisted
  &lt;&lt;
  reject IP is blddacklisted
</pre> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
