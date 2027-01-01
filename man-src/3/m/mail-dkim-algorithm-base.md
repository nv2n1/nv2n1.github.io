---
title: "Mail::DKIM::Algorithm::Base(3)"
name: "mail-dkim-algorithm-base"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-dkim-algorithm-base/"
description: "Mail::DKIM::Algorithm::Base – base class for DKIM \"algorithms\""
---

<p>Mail::DKIM::Algorithm::Base – base class for DKIM &quot;algorithms&quot;</p> <h2>VERSION</h2>
<p>version 1.20230212</p> <h2>SYNOPSIS</h2>
<pre><code>  my $algorithm = new Mail::DKIM::Algorithm::rsa_sha1(
                      Signature =&gt; $dkim_signature
                  );
  # add headers
  $algorithm-&gt;add_header("Subject: this is the subject\015\012");
  $algorithm-&gt;finish_header;
  # add body
  $algorithm-&gt;add_body("This is the body.\015\012");
  $algorithm-&gt;add_body("Another line of the body.\015\012");
  $algorithm-&gt;finish_body;
  # now sign or verify...
  # TODO...</code></pre><h2>CONSTRUCTOR</h2>
<p>You should not create an object of this class directly. Instead, use one of the DKIM algorithm implementation classes, such as rsa_sha1:</p>

<pre>  my $algorithm = new Mail::DKIM::Algorithm::rsa_sha1(
                      Signature =&gt; $dkim_signature
                  );
</pre> <h2>METHODS</h2> <h3><b>add_body()</b> - feeds part of the body into the algorithm/canonicalization</h3>
<pre>  $algorithm-&gt;add_body(&quot;This is the body.\015\012&quot;);
  $algorithm-&gt;add_body(&quot;Another line of the body.\015\012&quot;);
</pre>
<p>The body should be fed one &quot;line&quot; at a time.</p> <h3><b>add_header()</b> - feeds a header field into the algorithm/canonicalization</h3>
<pre>  $algorithm-&gt;add_header(&quot;Subject: this is the subject\015\012&quot;);
</pre>
<p>The header must start with the header field name and continue through any folded lines (including the embedded &lt;CRLF&gt; sequences). It terminates with the &lt;CRLF&gt; at the end of the header field.</p> <h3><b>finish_body()</b> - signals the end of the message body</h3>
<pre>  $algorithm-&gt;finish_body
</pre>
<p>Call this method when all lines from the body have been submitted. After calling this method, use <b>sign()</b> or <b>verify()</b> to get the results from the algorithm.</p> <h3><b>finish_header()</b> - signals the end of the header field block</h3>
<pre>  $algorithm-&gt;finish_header;
</pre>
<p>Call this method when all the headers have been submitted.</p> <h3><b>sign()</b> - generates a signature using a private key</h3>
<pre>  $base64 = $algorithm-&gt;sign($private_key);
</pre> <h3><b>signature()</b> - get/set the signature worked on by this algorithm</h3>
<pre>  my $old_signature = $algorithm-&gt;signature;
  $algorithm-&gt;signature($new_signature);
</pre> <h3><b>verify()</b> - verifies a signature</h3>
<pre>  $result = $algorithm-&gt;verify();
</pre>
<p>Must be called after <b>finish_body()</b>.</p>
<p>The result is a true/false value: true indicates the signature data is valid, false indicates it is invalid.</p>
<p>For an invalid signature, details may be obtained from $algorithm-&gt;{verification_details} or $@.</p> <h2>SEE ALSO</h2>
<p>Mail::DKIM</p> <h2>AUTHORS</h2>
<ul> <li>Jason Long &lt;jason@long.name&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li> <li>Bron Gondwana &lt;brong@fastmailteam.com&gt; (ARC)</li>
</ul> <h2>THANKS</h2>
<p>Work on ensuring that this module passes the ARC test suite was generously sponsored by Valimail (https://www.valimail.com/)</p> <h2>COPYRIGHT AND LICENSE</h2>
<ul> <li>Copyright (C) 2013 by Messiah College</li> <li>Copyright (C) 2010 by Jason Long</li> <li>Copyright (C) 2017 by Standcore LLC</li> <li>Copyright (C) 2020 by FastMail Pty Ltd</li>
</ul>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.6 or, at your option, any later version of Perl 5 you may have available.</p>
