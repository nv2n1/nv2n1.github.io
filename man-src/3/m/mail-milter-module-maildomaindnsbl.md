---
title: "Mail::Milter::Module::MailDomainDNSBL(3)"
name: "mail-milter-module-maildomaindnsbl"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-milter-module-maildomaindnsbl/"
description: "Mail::Milter::Module::MailDomainDNSBL – milter to accept/reject mail whose sender domain matches a DNSBL"
---

<p>Mail::Milter::Module::MailDomainDNSBL – milter to accept/reject mail whose sender domain matches a DNSBL</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mail::Milter::Module::MailDomainDNSBL;
    my $milter = new Mail::Milter::Module::MailDomainDNSBL('foo.spamlist.dom');
    my $milter2 = &amp;MailDomainDNSBL('foo.spamlist.dom'); # convenience
    $milter2-&gt;set_message('Mail from %M disallowed');</code></pre><h2>DESCRIPTION</h2>
<p>This milter module rejects any mail from a sender's domain (in the MAIL FROM part of the SMTP transaction, not in the From: header) matching a given DNS Blocking List (DNSBL). It can also function as a whitelisting Chain element; see &quot;accept_match()&quot;. (This is known as a &quot;RHSBL&quot; check in some anti-spam lingo.)</p>
<p>The check used by this module is a simple &quot;A&quot; record lookup, via the standard &quot;gethostbyname&quot; lookup mechanism. This method does not require the use of Net::DNS and is thus typically very fast.</p> <h2>METHODS</h2>
<p>new(DNSBL)</p><p>new(DNSBL, MATCHRECORD[, ...])</p>
<p>new(DNSBL, SUBREF)</p>
<p>Creates a MailDomainDNSBL object. DNSBL is the root host hierarchy to use for lookups. Three methods of matching can be used:</p>
<p>If no additional arguments are provided, the match succeeds if there is any address entry present for the DNSBL lookup; the values are not examined.</p>
<p>If one or more MATCHRECORD values are supplied, they are string representations of IPv4 addresses. If any of these match record values is the same as any address record returned by the DNSBL lookup, the match succeeds.</p>
<p>If a SUBREF (reference to a subroutine; may be an anonymous inline &quot;sub{}&quot;) is supplied, it is called for each of the address records returned by the DNSBL lookup. The subroutine should return 0 or undef to indicate a failed match, and nonzero to indicate a successful match. The subroutine receives two arguments: a binary-encoded four byte scalar that should be transformed as needed with &quot;inet_ntoa()&quot; or &quot;unpack&quot;, and the domain name being checked by the DNSBL.</p>
<p>accept_match(FLAG)</p>
<p>If FLAG is 0 (the default), a matching DNSBL will cause the mail to be rejected.</p>
<p>If FLAG is 1, a matching DNSBL will cause this module to return SMFIS_ACCEPT instead. This allows a &quot;MailDomainDNSBL&quot; to be used inside a &quot;Mail::Milter::Chain&quot; container (in accept_break(1) mode), to function as a whitelist rather than a blacklist.</p>
<p>This method returns a reference to the object itself, allowing this method call to be chained.</p>
<p>ignore_tempfail(FLAG)</p>
<p>If FLAG is 0 (the default), a DNSBL lookup which fails the underlying DNS query will cause the milter to return a temporary failure result (SMFIS_TEMPFAIL).</p>
<p>If FLAG is 1, a temporary DNS failure will be treated as if the lookup resulted in an empty record set (SMFIS_CONTINUE).</p>
<p>This method returns a reference to the object itself, allowing this method call to be chained.</p>
<p>check_superdomains(NUM)</p>
<p>If no match is returned by checking the domain name verbatim, recurse one level upward at a time and attempt the check again. If NUM is positive, the recursion will stop after NUM recursions; if negative, the recursion will stop when abs(NUM) domain levels have been reached. The default is 0, meaning that no recursion will be done.</p>
<p>For example, when checking the domain name FOO.BAR.BAZ.COM, NUM=1 will also check BAR.BAZ.COM; NUM=-1 will check BAR.BAZ.COM, BAZ.COM, and COM.</p>
<p>This method returns a reference to the object itself, allowing this method call to be chained.</p>
<p>set_message(MESSAGE)</p>
<p>Sets the message used when rejecting messages. This string may contain the substring %M, which will be replaced by the matching e-mail address, or %L, which will be replaced by the name of the matching DNSBL.</p>
<p>This method returns a reference to the object itself, allowing this method call to be chained.</p> <h2>AUTHOR</h2>
<p>Todd Vierling, &lt;tv@duh.org&gt; &lt;tv@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p>Mail::Milter::Object</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 78:</dt> 
<dd>You can't have =items (as at line 90) unless the first thing after the =over is an =item</dd>
</dl>
