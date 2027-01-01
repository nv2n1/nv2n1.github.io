---
title: "Mail::DKIM::Canonicalization::Base(3)"
name: "mail-dkim-canonicalization-base"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-dkim-canonicalization-base/"
description: "Mail::DKIM::Canonicalization::Base – base class for canonicalization methods"
---

<p>Mail::DKIM::Canonicalization::Base – base class for canonicalization methods</p> <h2>VERSION</h2>
<p>version 1.20230212</p> <h2>SYNOPSIS</h2>
<pre><code>  # canonicalization results get output to STDOUT
  my $method = new Mail::DKIM::Canonicalization::relaxed(
                    output_fh =&gt; *STDOUT,
                    Signature =&gt; $dkim_signature);
  # add headers
  $method-&gt;add_header("Subject: this is the subject\015\012");
  $method-&gt;finish_header(Headers =&gt; \@all_headers);
  # add body
  $method-&gt;add_body("This is the body.\015\012");
  $method-&gt;add_body("Another two lines\015\012of the body.\015\012");
  $method-&gt;finish_body;
  # this adds the signature to the end
  $method-&gt;finish_message;</code></pre><h2>CONSTRUCTOR</h2>
<p>Use the <b>new()</b> method of the desired canonicalization implementation class to construct a canonicalization object. E.g.</p>

<pre>  my $method = new Mail::DKIM::Canonicalization::relaxed(
                    output_fh =&gt; *STDOUT,
                    Signature =&gt; $dkim_signature);
</pre>
<p>The constructors accept these arguments:</p>
<dl> 
<dt>Signature</dt> 
<dd>(Required) Provide the DKIM signature being constructed (if the message is being signed), or the DKIM signature being verified (if the message is being verified). The canonicalization method either writes parameters to the signature, or reads parameters from the signature (e.g. the h= tag).</dd> 
<dt>output</dt> 
<dd>If specified, the canonicalized message will be passed to this object with the PRINT method.</dd> 
<dt>output_digest</dt> 
<dd>If specified, the canonicalized message will be added to this digest. (Uses the <b>add()</b> method.)</dd> 
<dt>output_fh</dt> 
<dd>If specified, the canonicalized message will be written to this file handle.</dd>
</dl>
<p>If none of the output parameters are specified, then the canonicalized message is appended to an internal buffer. The contents of this buffer can be accessed using the <b>result()</b> method.</p> <h2>METHODS</h2> <h3><b>add_body()</b> - feeds part of the body into the canonicalization</h3>
<pre>  $method-&gt;add_body(&quot;This is the body.\015\012&quot;);
  $method-&gt;add_body(&quot;Another two lines\015\012of the body.\015\012&quot;);
</pre>
<p>The body should be fed one or more &quot;lines&quot; at a time. I.e. do not feed part of a line.</p> <h3><b>finish_header()</b> - called when the header has been completely parsed</h3>
<pre>  $method-&gt;finish_header(Headers =&gt; \@all_headers);
</pre>
<p>Formerly the canonicalization object would only get the header data through successive invocations of <b>add_header()</b>. However, that required the canonicalization object to store a copy of the entire header so that it could choose the order in which headers were fed to the digest object. This is inefficient use of memory, since a message with many signatures may use many canonicalization objects and each canonicalization object has its own copy of the header.</p>
<p>The headers array is an array of one element per header field, with the headers not processed/canonicalized in any way.</p> <h3><b>result()</b></h3>
<pre>  my $result = $method-&gt;result;
</pre>
<p>If you did not specify an object or handle to send the output to, the result of the canonicalization is stored in the canonicalization method itself, and can be accessed using this method.</p> <h2>SEE ALSO</h2>
<p>Mail::DKIM</p> <h2>AUTHORS</h2>
<ul> <li>Jason Long &lt;jason@long.name&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li> <li>Bron Gondwana &lt;brong@fastmailteam.com&gt; (ARC)</li>
</ul> <h2>THANKS</h2>
<p>Work on ensuring that this module passes the ARC test suite was generously sponsored by Valimail (https://www.valimail.com/)</p> <h2>COPYRIGHT AND LICENSE</h2>
<ul> <li>Copyright (C) 2013 by Messiah College</li> <li>Copyright (C) 2010 by Jason Long</li> <li>Copyright (C) 2017 by Standcore LLC</li> <li>Copyright (C) 2020 by FastMail Pty Ltd</li>
</ul>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.6 or, at your option, any later version of Perl 5 you may have available.</p>
