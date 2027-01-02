---
title: "Net::SMTPS(3)"
name: "net-smtps"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-smtps/"
description: "Net::SMTPS – SSL/STARTTLS support for Net::SMTP"
---

<p>Net::SMTPS – SSL/STARTTLS support for Net::SMTP</p> <h2>SYNOPSYS</h2>
<pre>    use Net::SMTPS;
    my $ssl = 'starttls';   # 'ssl' / 'starttls' / undef
    my $smtp = Net::SMTPS-&gt;new(&quot;smtp.example.com&quot;, Port =&gt; 587, doSSL =&gt; $ssl);
</pre> <h2>DESCRIPTION</h2>
<p>This module implements a wrapper for Net::SMTP, enabling over-SSL/STARTTLS support. This module inherits most of all the methods from Net::SMTP(2.X). You may use all the friendly options that came bundled with Net::SMTP. You can control the SSL usage with the options of <b>new()</b> constructor method. 'doSSL' option is the switch, and, If you would like to control detailed SSL settings, you can set SSL_* options that are brought from IO::Socket::SSL. Please see the document of IO::Socket::SSL about these options detail.</p>
<p>Just one method difference from the Net::SMTP, you can select SMTP AUTH mechanism as the third option of <b>auth()</b> method.</p>
<p>As of Version 3.10 of Net::SMTP(libnet) includes SSL/STARTTLS capabilities, so this wrapper module's significance disappareing.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( [ HOST ] [, OPTIONS ] )</dt> 
<dd>A few options added to Net::SMTP(2.X). <p><b>doSSL</b> { &quot;ssl&quot; | &quot;starttls&quot; | undef } - to specify SSL connection type. &quot;ssl&quot; makes connection wrapped with SSL, &quot;starttls&quot; uses SMTP command &quot;STARTTLS&quot;.</p> </dd>
</dl> <h2>METHODS</h2>
<p>Most of all methods of Net::SMTP are inherited as is, except <b>auth()</b>.</p>
<dl> 
<dt>auth ( USERNAME, PASSWORD [, AUTHMETHOD])</dt> 
<dd>Attempt SASL authentication through Authen::SASL module. AUTHMETHOD is your required method of authentication, like 'CRAM-MD5', 'LOGIN', ... etc. If your selection does not match the server-offerred AUTH mechanism, authentication negotiation may fail.</dd> 
<dt>starttls ( SSLARGS )</dt> 
<dd>Upgrade existing plain connection to SSL.</dd>
</dl> <h2>BUGS</h2>
<p>Constructor option 'Debug =&gt; (N)' (for Net::Cmd) also sets $IO::Socket::SSL::DEBUG when SSL is enabled. You can set 'Debug_SSL =&gt; {0-3}' separately.</p> <h2>SEE ALSO</h2>
<p>Net::SMTP, IO::Socket::SSL, Authen::SASL</p> <h2>AUTHOR</h2>
<p>Tomo.M &lt;tomo at cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2020 Tomo.M All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
