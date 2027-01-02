---
title: "XMLRPC::Transport::POP3(3)"
name: "xmlrpc-transport-pop3"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlrpc-transport-pop3/"
description: "XMLRPC::Transport::POP3 – Server side POP3 support for XMLRPC::Lite"
---

<p>XMLRPC::Transport::POP3 – Server side POP3 support for XMLRPC::Lite</p> <h2>SYNOPSIS</h2>
<pre><code>  use XMLRPC::Transport::POP3;
  my $server = XMLRPC::Transport::POP3::Server
    -&gt; new('pop://pop.mail.server')
    # if you want to have all in one place
    # -&gt; new('pop://user:password@pop.mail.server')
    # or, if you have server that supports MD5 protected passwords
    # -&gt; new('pop://user:password;AUTH=+APOP@pop.mail.server')
    # specify path to My/Examples.pm here
    -&gt; dispatch_to('/Your/Path/To/Deployed/Modules', 'Module::Name', 'Module::method');
  # you don't need to use next line if you specified your password in new()
  $server-&gt;login('user' =&gt; 'password') or die "Can't authenticate to POP3 server\n";
  # handle will return number of processed mails
  # you can organize loop if you want
  do { $server-&gt;handle } while sleep 10;
  # you may also call $server-&gt;quit explicitly to purge deleted messages</code></pre> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2001 Paul Kulchenko. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Paul Kulchenko (paulclinger@yahoo.com)</p>
