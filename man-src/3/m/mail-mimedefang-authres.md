---
title: "Mail::MIMEDefang::Authres(3)"
name: "mail-mimedefang-authres"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mimedefang-authres/"
description: "Mail::MIMEDefang::Authres – Authentication Results interface for MIMEDefang"
---

<p>Mail::MIMEDefang::Authres – Authentication Results interface for MIMEDefang</p> <h2>DESCRIPTION</h2>
<p>Mail::MIMEDefang::Authres is a module used to add Authentication Results headers from <i>mimedefang-filter</i>.</p> <h2>METHODS</h2>
<dl> 
<dt>md_authres</dt> 
<dd>Returns a mail Authentication-Results header value. The method accepts the following parameters:</dd>
</dl> <dl> 
<dt>$email</dt> 
<dd>The email address of the sender</dd> 
<dt>$relayip</dt> 
<dd>The relay ip address</dd> 
<dt>$serverdomain</dt> 
<dd>The domain name of the server where MIMEDefang is running on</dd> 
<dt>$helo (optional)</dt> 
<dd>The MTA helo server name</dd>
</dl>
