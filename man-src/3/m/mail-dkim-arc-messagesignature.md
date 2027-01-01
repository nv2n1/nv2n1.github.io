---
title: "Mail::DKIM::ARC::MessageSignature(3)"
name: "mail-dkim-arc-messagesignature"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-dkim-arc-messagesignature/"
description: "Mail::DKIM::ARC::MessageSignature – Subclass of Mail::DKIM::Signature which represents a ARC-Message-Signature header"
---

<p>Mail::DKIM::ARC::MessageSignature – Subclass of Mail::DKIM::Signature which represents a ARC-Message-Signature header</p> <h2>VERSION</h2>
<p>version 1.20230212</p> <h2>CONSTRUCTORS</h2> <h3><b>new()</b> - create a new signature from parameters</h3>
<pre>  my $signature = Mail::DKIM::ARC::MessageSignature-&gt;new(
                      [ Algorithm =&gt; 'rsa-sha256', ]
                      [ Signature =&gt; $base64, ]
                      [ Method =&gt; 'relaxed', ]
                      [ Domain =&gt; 'example.org', ]
                      [ Instance =&gt; 1, ]
                      [ Headers =&gt; 'from:subject:date:message-id', ]
                      [ Query =&gt; 'dns', ]
                      [ Selector =&gt; 'alpha', ]
                      [ Timestamp =&gt; time(), ]
                      [ Expiration =&gt; time() + 86400, ]
                  );
</pre>
<p>The only differences between this module and Mail::DKIM::Signature are the header name, and that 'instance' is an integer rather than a base64 encoded value.</p> <h3><b>instance()</b> - get or set the signing instance (i=) field</h3>
<pre>  my $i = $signature-&gt;instance;
</pre>
<p>Instances must be integers less than 1024 according to the spec.</p>
<p>NOTE: the i= field is &quot;Identity&quot; in DKIM and is a base64 value, but in ARC it is &quot;Instance&quot; and an integer. The parsing routine does not check that the i= value is a number.</p> <h2>SEE ALSO</h2>
<p>Mail::DKIM::Signature for DKIM-Signature headers</p> <h2>AUTHORS</h2>
<ul> <li>Jason Long &lt;jason@long.name&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li> <li>Bron Gondwana &lt;brong@fastmailteam.com&gt; (ARC)</li>
</ul> <h2>THANKS</h2>
<p>Work on ensuring that this module passes the ARC test suite was generously sponsored by Valimail (https://www.valimail.com/)</p> <h2>COPYRIGHT AND LICENSE</h2>
<ul> <li>Copyright (C) 2013 by Messiah College</li> <li>Copyright (C) 2010 by Jason Long</li> <li>Copyright (C) 2017 by Standcore LLC</li> <li>Copyright (C) 2020 by FastMail Pty Ltd</li>
</ul>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.6 or, at your option, any later version of Perl 5 you may have available.</p>
