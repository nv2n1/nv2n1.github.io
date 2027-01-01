---
title: "Mail::MIMEDefang::SPF(3)"
name: "mail-mimedefang-spf"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mimedefang-spf/"
description: "Mail::MIMEDefang::SPF – Sender Policy Framework interface for MIMEDefang"
---

<p>Mail::MIMEDefang::SPF – Sender Policy Framework interface for MIMEDefang</p> <h2>DESCRIPTION</h2>
<p>Mail::MIMEDefang::SPF is a module used to check for Sender Policy Framework headers from <i>mimedefang-filter</i>.</p> <h2>METHODS</h2>
<dl> 
<dt>md_spf_verify</dt> 
<dd>Returns code and explanation of Sender Policy Framework check. <p>Possible return code values are: &quot;pass&quot;, &quot;fail&quot;, &quot;softfail&quot;, &quot;neutral&quot;, &quot;none&quot;, &quot;error&quot;, &quot;permerror&quot;, &quot;temperror&quot;, &quot;invalid&quot;</p> <p>The method accepts the following parameters:</p> </dd>
</dl> <dl> 
<dt>$email</dt> 
<dd>The email address of the sender</dd> 
<dt>$relayip</dt> 
<dd>The relay ip address</dd> 
<dt>$helo (optional)</dt> 
<dd>The MTA helo server name</dd>
</dl>
