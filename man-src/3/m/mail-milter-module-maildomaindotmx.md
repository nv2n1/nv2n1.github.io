---
title: "Mail::Milter::Module::MailDomainDotMX(3)"
name: "mail-milter-module-maildomaindotmx"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-milter-module-maildomaindotmx/"
description: "Mail::Milter::Module::MailDomainDotMX – milter to reject mail whose sender domain publishes a null MX record"
---

<p>Mail::Milter::Module::MailDomainDotMX – milter to reject mail whose sender domain publishes a null MX record</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mail::Milter::Module::MailDomainDotMX;
    my $milter = new Mail::Milter::Module::MailDomainDotMX;
    my $milter2 = &amp;MailDomainDotMX; # convenience
    $milter2-&gt;set_message('Mail from %M domain invalid (has dot-MX record)');</code></pre><h2>DESCRIPTION</h2>
<p>This milter module rejects any mail from a sender's domain (in the MAIL FROM part of the SMTP transaction, not in the From: header) if that domain publishes a &quot;null&quot;, or &quot;dot&quot; MX record. Such a record looks like the following in DNS:</p>

<pre>    example.com. IN MX 0 .
</pre>
<p>This lookup requires the Net::DNS module to be installed in order to fetch the MX record.</p>
<p>An extra check as to whether the MX is valid is not (yet) done here. It is currently assumed that the MTA does rudimentary checking for the presence of a valid MX or A record on the sending domain.</p> <h2>METHODS</h2>
<p><b>new()</b></p><p>Creates a MailDomainDotMX object. There are no arguments to configure this module, as it is a fixed check.</p>
<p>ignore_tempfail(FLAG)</p>
<p>If FLAG is 0 (the default), a DNS lookup which fails the underlying DNS query will cause the milter to return a temporary failure result (SMFIS_TEMPFAIL).</p>
<p>If FLAG is 1, a temporary DNS failure will be treated as if the lookup resulted in an empty record set (SMFIS_CONTINUE).</p>
<p>This method returns a reference to the object itself, allowing this method call to be chained.</p>
<p>set_message(MESSAGE)</p>
<p>Sets the message used when rejecting messages. This string may contain the substring %M, which will be replaced by the matching e-mail address.</p>
<p>This method returns a reference to the object itself, allowing this method call to be chained.</p> <h2>AUTHOR</h2>
<p>Todd Vierling, &lt;tv@duh.org&gt; &lt;tv@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p>Mail::Milter::Object</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 83:</dt> 
<dd>You can't have =items (as at line 95) unless the first thing after the =over is an =item</dd>
</dl>
