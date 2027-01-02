---
title: "Mail::Milter::Module::ConnectRegex(3)"
name: "mail-milter-module-connectregex"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-milter-module-connectregex/"
description: "Mail::Milter::Module::ConnectRegex – milter to accept/reject connecting hosts matching regex(es)"
---

<p>Mail::Milter::Module::ConnectRegex – milter to accept/reject connecting hosts matching regex(es)</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mail::Milter::Module::ConnectRegex;
    my $milter = new Mail::Milter::Module::ConnectRegex('^foo$');
    my $milter2 = &amp;ConnectRegex(qw{^foo$ ^bar$}); # convenience
    $milter2-&gt;set_message('Connections from %H disallowed');</code></pre><h2>DESCRIPTION</h2>
<p>This milter module rejects any connecting host whose hostname or IP address matches user-supplied regular expressions. It can also function as a whitelisting Chain element; see &quot;accept_match()&quot;.</p> <h2>METHODS</h2>
<p>new(REGEX[, ...])</p><p>Accepts one or more regular expressions, as strings or qr// precompiled regexes. They are tested in sequence, and the first match terminates checking. Note that all IP address literals will be enclosed in [square brackets]; so to test an IP address rather than a hostname, ensure those brackets exist:</p>

<pre>    ^\[ADDRESS\]$
</pre>
<p>accept_match(FLAG)</p>
<p>If FLAG is 0 (the default), a matching regex will cause the connection to be rejected.</p>
<p>If FLAG is 1, a matching regex will cause this module to return SMFIS_ACCEPT instead. This allows a &quot;ConnectRegex&quot; to be used inside a &quot;Mail::Milter::Chain&quot; container (in accept_break(1) mode), to function as a whitelist rather than a blacklist.</p>
<p>This method returns a reference to the object itself, allowing this method call to be chained.</p>
<p>set_message(MESSAGE)</p>
<p>Sets the message used when rejecting connections. This string may contain the substring %H, which will be replaced by the matching hostname or IP address.</p>
<p>This method returns a reference to the object itself, allowing this method call to be chained.</p> <h2>BUGS</h2>
<p>In Sendmail 8.11 and 8.12, a milter rejection at &quot;connect&quot; stage does not allow the reply message to be set -- it simply becomes &quot;not accepting messages&quot;. However, this module still attempts to set the reply code and message in the hope that this will be fixed.</p> <h2>AUTHOR</h2>
<p>Todd Vierling, &lt;tv@duh.org&gt; &lt;tv@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p>Mail::Milter::Object</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 71:</dt> 
<dd>You can't have =items (as at line 83) unless the first thing after the =over is an =item</dd>
</dl>
