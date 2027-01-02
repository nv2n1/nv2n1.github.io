---
title: "Email::Sender::Transport::SMTP(3)"
name: "email-sender-transport-smtp"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-sender-transport-smtp/"
description: "Email::Sender::Transport::SMTP – send email over SMTP"
---

<p>Email::Sender::Transport::SMTP – send email over SMTP</p> <h2>VERSION</h2>
<p>version 2.601</p> <h2>DESCRIPTION</h2>
<p>This transport is used to send email over SMTP, either with or without secure sockets (SSL/TLS). It is one of the most complex transports available, capable of partial success.</p>
<p>For a potentially more efficient version of this transport, see Email::Sender::Transport::SMTP::Persistent.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2>
<p>The following attributes may be passed to the constructor:</p>
<dl> 
<dt>&quot;hosts&quot;: an arrayref of names of the host to try, in order; defaults to a single element array containing &quot;localhost&quot;</dt> 
<dd>The attribute &quot;host&quot; may be given, instead, which contains a single hostname.</dd> 
<dt>&quot;ssl&quot;: if 'starttls', use STARTTLS; if 'ssl' (or 1), connect securely; if 'maybestarttls', use STARTTLS if available; otherwise, no security</dt> 
 
<dt>&quot;ssl_options&quot;: passed to Net::SMTP constructor for 'ssl' connections or to starttls for 'starttls' or 'maybestarttls' connections; should contain extra options for IO::Socket::SSL</dt> 
 
<dt>&quot;port&quot;: port to connect to; defaults to 25 for non-SSL, 465 for 'ssl', 587 for 'starttls'</dt> 
 
<dt>&quot;timeout&quot;: maximum time in secs to wait for server; default is 120</dt> 
 
<dt>&quot;sasl_username&quot;: the username to use for auth; optional</dt> 
 
<dt>&quot;sasl_password&quot;: the password to use for auth; required if &quot;sasl_username&quot; is provided</dt> 
 
<dt>&quot;sasl_authenticator&quot;: An &quot;Authen::SASL&quot; instance to use for auth; optional</dt> 
<dd>The &quot;sasl_authenticator&quot; and &quot;sasl_username&quot; attributes are mutually exclusive.</dd> 
<dt>&quot;allow_partial_success&quot;: if true, will send data even if some recipients were rejected; defaults to false</dt> 
 
<dt>&quot;helo&quot;: what to say when saying HELO; no default</dt> 
 
<dt>&quot;localaddr&quot;: local address from which to connect</dt> 
 
<dt>&quot;localport&quot;: local port from which to connect</dt> 
 
<dt>&quot;debug&quot;: if true, put the Net::SMTP object in debug mode</dt> 

</dl> <h2>PARTIAL SUCCESS</h2>
<p>If &quot;allow_partial_success&quot; was set when creating the transport, the transport may return Email::Sender::Success::Partial objects. Consult that module's documentation.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
