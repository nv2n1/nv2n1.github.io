---
title: "Net::SMTP::SSL(3)"
name: "net-smtp-ssl"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-smtp-ssl/"
description: "Net::SMTP::SSL – SSL support for Net::SMTP"
---

<p>Net::SMTP::SSL – SSL support for Net::SMTP</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::SMTP::SSL;
  
  my $smtps = Net::SMTP::SSL-&gt;new("example.com", Port =&gt; 465);</code></pre><h2>DEPRECATED</h2>
<p><b>Hey! Read this!</b></p>
<p>Since Net::SMTP v1.28 (2014-10-08), Net::SMTP itself has support for SMTP over SSL, and also for STARTTLS. Use Net::SMTP, not Net::SMTP::SSL.</p> <h2>DESCRIPTION</h2>
<p>Implements the same API as Net::SMTP, but uses IO::Socket::SSL for its network operations. Due to the nature of &quot;Net::SMTP&quot;'s &quot;new&quot; method, it is not overridden to make use of a default port for the SMTPS service. Perhaps future versions will be smart like that. Port 465 is usually what you want, and it's not a pain to specify that.</p>
<p>For interface documentation, please see Net::SMTP.</p> <h2>SEE ALSO</h2>
<p>Net::SMTP, IO::Socket::SSL, perl.</p> <h2>AUTHOR</h2>
<p>Casey West, &lt;<i>casey@geeknest.com</i>&gt;.</p> <h2>COPYRIGHT</h2>
<pre>  Copyright (c) 2004 Casey West.  All rights reserved.
  This module is free software; you can redistribute it and/or modify it
  under the same terms as Perl itself.
</pre>
