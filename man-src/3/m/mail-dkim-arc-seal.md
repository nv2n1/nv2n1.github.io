---
title: "Mail::DKIM::ARC::Seal(3)"
name: "mail-dkim-arc-seal"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-dkim-arc-seal/"
description: "Mail::DKIM::ARC::Seal – represents a ARC-Seal header"
---

<p>Mail::DKIM::ARC::Seal – represents a ARC-Seal header</p> <h2>VERSION</h2>
<p>version 1.20230212</p> <h2>CONSTRUCTORS</h2> <h3><b>new()</b> - create a new signature from parameters</h3>
<pre>  my $signature = Mail::DKIM::ARC::Seal-&gt;new(
                      [ Algorithm =&gt; 'rsa-sha256', ]
                      [ Signature =&gt; $base64, ]
                      [ Domain =&gt; 'example.org', ]
                      [ Instance =&gt; 1, ]
                      [ Chain =&gt; 'none', ] # none|fail|pass
                      [ Query =&gt; 'dns', ]
                      [ Selector =&gt; 'alpha', ]
                      [ Timestamp =&gt; time(), ]
                      [ Expiration =&gt; time() + 86400, ]
                  );
</pre>
<p>The ARC-Seal is similar to a DKIM signature but with the following changes:</p>
<p>https://tools.ietf.org/html/draft-ietf-dmarc-arc-protocol-06</p>
<p>5.1.1.1. Tags in the ARC-Seal Header Field Value</p>

<pre>   The following tags are the only supported tags for an ARC-Seal field.
   All of them MUST be present.  Unknown tags MUST be ignored and do not
   affect the validity of the header.
   o  a = hash algorithm; syntax is the same as the &quot;a=&quot; tag defined in
      Section 3.5 of [RFC6376];
   o  b = digital signature; syntax is the same as the &quot;b=&quot; tag defined
      in Section 3.5 of [RFC6376];
   o  cv = chain validation status: valid values:
      *  'none' = no pre-existing chain;
      *  'fail' = the chain as received does not or can not validate; or
      *  'pass' = valid chain received.
   o  d = domain for key; syntax is the same as the &quot;d=&quot; tag defined in
      Section 3.5 of [RFC6376];
   o  i = &quot;instance&quot; or sequence number; monotonically increasing at
      each &quot;sealing&quot; entity, beginning with '1', see Section 5.1.1.1.1
      regarding the valid range
   o  s = selector for key; syntax is the same as the &quot;s=&quot; tag defined
      in Section 3.5 of [RFC6376];
   o  t = timestamp; syntax is the same as the &quot;t=&quot; tag defined in
      Section 3.5 of [RFC6376].
</pre> <h3><b>chain()</b> - get or set the chain parameter (cv=) field</h3>
<p>This must be one of &quot;pass&quot;, &quot;fail&quot; or &quot;none&quot;. For a chain to be valid, the very first (i=1) seal MUST be cv=none, and all further seals MUST be cv=pass.</p> <h3><b>instance()</b> - get or set the signing instance (i=) field</h3>
<pre>  my $i = $signature-&gt;instance;
</pre>
<p>Instances must be integers less than 1024 according to the spec.</p> <h2>SEE ALSO</h2>
<p>Mail::DKIM::Signature for DKIM-Signature headers</p>
<p>Mail::DKIM::ARC::MessageSignature for ARC-Message-Signature headers</p> <h2>AUTHORS</h2>
<ul> <li>Jason Long &lt;jason@long.name&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li> <li>Bron Gondwana &lt;brong@fastmailteam.com&gt; (ARC)</li>
</ul> <h2>THANKS</h2>
<p>Work on ensuring that this module passes the ARC test suite was generously sponsored by Valimail (https://www.valimail.com/)</p> <h2>COPYRIGHT AND LICENSE</h2>
<ul> <li>Copyright (C) 2013 by Messiah College</li> <li>Copyright (C) 2010 by Jason Long</li> <li>Copyright (C) 2017 by Standcore LLC</li> <li>Copyright (C) 2020 by FastMail Pty Ltd</li>
</ul>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.6 or, at your option, any later version of Perl 5 you may have available.</p>
