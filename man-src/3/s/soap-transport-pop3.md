---
title: "SOAP::Transport::POP3(3)"
name: "soap-transport-pop3"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-transport-pop3/"
description: "SOAP::Transport::POP3 – Server side POP3 support for SOAP::Lite"
---

<p>SOAP::Transport::POP3 – Server side POP3 support for SOAP::Lite</p> <h2>SYNOPSIS</h2>
<pre><code>  use SOAP::Transport::POP3;
  my $server = SOAP::Transport::POP3::Server
    -&gt; new('pop://pop.mail.server')
    # if you want to have all in one place
    # -&gt; new('pop://user:password@pop.mail.server')
    # or, if you have server that supports MD5 protected passwords
    # -&gt; new('pop://user:password;AUTH=+APOP@pop.mail.server')
    # specify list of objects-by-reference here
    -&gt; objects_by_reference(qw(My::PersistentIterator My::SessionIterator My::Chat))
    # specify path to My/Examples.pm here
    -&gt; dispatch_to('/Your/Path/To/Deployed/Modules', 'Module::Name', 'Module::method')
  ;
  # you don't need to use next line if you specified your password in new()
  $server-&gt;login('user' =&gt; 'password') or die "Can't authenticate to POP3 server\n";
  # handle will return number of processed mails
  # you can organize loop if you want
  do { $server-&gt;handle } while sleep 10;
  # you may also call $server-&gt;quit explicitly to purge deleted messages</code></pre> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2001 Paul Kulchenko. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Paul Kulchenko (paulclinger@yahoo.com)</p>
