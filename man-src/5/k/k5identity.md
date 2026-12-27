---
title: "k5identity(5)"
name: "k5identity"
section: "5"
letter: "k"
url: "/docs/linux/man/5-k5identity/"
description: "k5identity – Kerberos V5 client principal selection rules"
---

<p>k5identity – Kerberos V5 client principal selection rules</p> <h2>DESCRIPTION</h2>
<p>The .k5identity file, which resides in a user's home directory, contains a list of rules for selecting a client principals based on the server being accessed. These rules are used to choose a credential cache within the cache collection when possible.</p>
<p>Blank lines and lines beginning with <b>#</b> are ignored. Each line has the form:</p> <p><i>principal</i> <i>field</i>=<i>value</i> ...</p><p>If the server principal meets all of the field constraints, then principal is chosen as the client principal. The following fields are recognized:</p> <dl> 
<dt><b>realm</b></dt> 
<dd>If the realm of the server principal is known, it is matched against <i>value</i>, which may be a pattern using shell wildcards. For host-based server principals, the realm will generally only be known if there is a <i>[domain_realm]</i> section in <i>krb5.conf</i> with a mapping for the hostname.</dd> 
<dt><b>service</b></dt> 
<dd>If the server principal is a host-based principal, its service component is matched against <i>value</i>, which may be a pattern using shell wildcards.</dd> 
<dt><b>host</b></dt> 
<dd>If the server principal is a host-based principal, its hostname component is converted to lower case and matched against <i>value</i>, which may be a pattern using shell wildcards. <p>If the server principal matches the constraints of multiple lines in the .k5identity file, the principal from the first matching line is used. If no line matches, credentials will be selected some other way, such as the realm heuristic or the current primary cache.</p> </dd>
</dl><h2>EXAMPLE</h2>
<p>The following example .k5identity file selects the client principal <b>alice@KRBTEST.COM</b> if the server principal is within that realm, the principal <b>alice/root@EXAMPLE.COM</b> if the server host is within a servers subdomain, and the principal <b>alice/mail@EXAMPLE.COM</b> when accessing the IMAP service on <b>mail.example.com</b>:</p> 
<pre>alice@KRBTEST.COM       realm=KRBTEST.COM
alice/root@EXAMPLE.COM  host=*.servers.example.com
alice/mail@EXAMPLE.COM  host=mail.example.com service=imap
</pre>
<h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-kerberos/">kerberos</a>(1), <i>krb5.conf</i></p> <h2>AUTHOR</h2>
<p>MIT</p> <h2>COPYRIGHT</h2>
<p>1985-2025, MIT</p>
