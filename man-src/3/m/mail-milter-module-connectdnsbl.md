---
title: "Mail::Milter::Module::ConnectDNSBL(3)"
name: "mail-milter-module-connectdnsbl"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-milter-module-connectdnsbl/"
description: "Mail::Milter::Module::ConnectDNSBL – milter to accept/reject connecting hosts matching DNSBLs"
---

<p>Mail::Milter::Module::ConnectDNSBL – milter to accept/reject connecting hosts matching DNSBLs</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mail::Milter::Module::ConnectDNSBL;
    my $milter = new Mail::Milter::Module::ConnectDNSBL('foo.spamlist.dom');
    my $milter2 = &amp;ConnectDNSBL('foo.spamlist.dom'); # convenience
    $milter2-&gt;set_message('Connections from %A disallowed');</code></pre><h2>DESCRIPTION</h2>
<p>This milter module rejects any connecting host whose IPv4 address matches a given DNS Blocking List (DNSBL). It can also function as a whitelisting Chain element; see &quot;accept_match()&quot;.</p>
<p>The check used by this module is a simple &quot;A&quot; record lookup, via the standard &quot;gethostbyname&quot; lookup mechanism. This method does not require the use of Net::DNS and is thus typically very fast.</p>
<p>(Note: If the connecting host is not using IPv4, this module will simply be a passthrough using SMFIS_CONTINUE.)</p> <h2>METHODS</h2>
<p>new(DNSBL)</p><p>new(DNSBL, MATCHRECORD[, ...])</p>
<p>new(DNSBL, SUBREF)</p>
<p>Creates a ConnectDNSBL object. DNSBL is the root host hierarchy to use for lookups. Three methods of matching can be used:</p>
<p>If no additional arguments are provided, the match succeeds if there is any address entry present for the DNSBL lookup; the values are not examined.</p>
<p>If one or more MATCHRECORD values are supplied, they are string representations of IPv4 addresses. If any of these match record values is the same as any address record returned by the DNSBL lookup, the match succeeds.</p>
<p>If a SUBREF (reference to a subroutine; may be an anonymous inline &quot;sub{}&quot;) is supplied, it is called for each of the address records returned by the DNSBL lookup. The subroutine should return 0 or undef to indicate a failed match, and nonzero to indicate a successful match. The subroutine receives a binary-encoded four byte scalar that should be transformed as needed with &quot;inet_ntoa()&quot; or &quot;unpack&quot;.</p>
<p>accept_match(FLAG)</p>
<p>If FLAG is 0 (the default), a matching DNSBL will cause the connection to be rejected.</p>
<p>If FLAG is 1, a matching DNSBL will cause this module to return SMFIS_ACCEPT instead. This allows a &quot;ConnectDNSBL&quot; to be used inside a &quot;Mail::Milter::Chain&quot; container (in accept_break(1) mode), to function as a whitelist rather than a blacklist.</p>
<p>This method returns a reference to the object itself, allowing this method call to be chained.</p>
<p>ignore_tempfail(FLAG)</p>
<p>If FLAG is 0 (the default), a DNSBL lookup which fails the underlying DNS query will cause the milter to return a temporary failure result (SMFIS_TEMPFAIL).</p>
<p>If FLAG is 1, a temporary DNS failure will be treated as if the lookup resulted in an empty record set (SMFIS_CONTINUE).</p>
<p>This method returns a reference to the object itself, allowing this method call to be chained.</p>
<p>set_message(MESSAGE)</p>
<p>Sets the message used when rejecting connections. This string may contain the substring %A, which will be replaced by the matching IPv4 address, or %L, which will be replaced by the name of the matching DNSBL.</p>
<p>This method returns a reference to the object itself, allowing this method call to be chained.</p> <h2>BUGS</h2>
<p>In Sendmail 8.11 and 8.12, a milter rejection at &quot;connect&quot; stage does not allow the reply message to be set -- it simply becomes &quot;not accepting messages&quot;. However, this module still attempts to set the reply code and message in the hope that this will be fixed.</p> <h2>AUTHOR</h2>
<p>Todd Vierling, &lt;tv@duh.org&gt; &lt;tv@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p>Mail::Milter::Object</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 79:</dt> 
<dd>You can't have =items (as at line 91) unless the first thing after the =over is an =item</dd>
</dl>
