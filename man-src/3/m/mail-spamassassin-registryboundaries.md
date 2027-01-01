---
title: "Mail::SpamAssassin::RegistryBoundaries(3)"
name: "mail-spamassassin-registryboundaries"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-registryboundaries/"
description: "Mail::SpamAssassin::RegistryBoundaries – domain delegation rules"
---

<p>Mail::SpamAssassin::RegistryBoundaries – domain delegation rules</p> <h2>METHODS</h2>
<dl> 
<dt>($hostname, $domain) = split_domain ($fqdn, $is_ascii)</dt> 
<dd>Cut a fully-qualified hostname into the hostname part and the domain part, splitting at the DNS registry boundary. <p>Examples:</p>  <pre>    &quot;www.foo.com&quot; =&gt; ( &quot;www&quot;, &quot;foo.com&quot; )
    &quot;www.foo.co.uk&quot; =&gt; ( &quot;www&quot;, &quot;foo.co.uk&quot; )
    </pre> <p>If $is_ascii given and true, skip <b>idn_to_ascii()</b> conversion</p> </dd> 
<dt>$domain = trim_domain($fqdn, $is_ascii)</dt> 
<dd>Cut a fully-qualified hostname into the hostname part and the domain part, returning just the domain. <p>Examples:</p>  <pre>    &quot;www.foo.com&quot; =&gt; &quot;foo.com&quot;
    &quot;www.foo.co.uk&quot; =&gt; &quot;foo.co.uk&quot;
    </pre> <p>If $is_ascii given and true, skip <b>idn_to_ascii()</b> conversion</p> </dd> 
<dt>$ok = is_domain_valid($dom, $is_ascii)</dt> 
<dd>Return 1 if the domain/hostname uses valid known TLD, &quot;undef&quot; otherwise. <p>If $is_ascii given and true, skip <b>idn_to_ascii()</b> conversion.</p> <p>Note that this only checks the TLD validity and nothing else. To verify that the complete fqdn is in a valid legal format, <b>Util::is_fqdn_valid()</b> can additionally be used.</p> </dd>
</dl>
