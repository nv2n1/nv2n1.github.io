---
title: "Mail::DKIM::DkSignature(3)"
name: "mail-dkim-dksignature"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-dkim-dksignature/"
description: "Mail::DKIM::DkSignature – represents a DomainKeys-Signature header"
---

<p>Mail::DKIM::DkSignature – represents a DomainKeys-Signature header</p> <h2>VERSION</h2>
<p>version 1.20230212</p> <h2>CONSTRUCTORS</h2> <h3><b>new()</b></h3>
<p>Create a new DomainKey signature from parameters</p>

<pre>  my $signature = Mail::DKIM::DkSignature-&gt;new(
                      [ Algorithm =&gt; 'rsa-sha1', ]
                      [ Signature =&gt; $base64, ]
                      [ Method =&gt; 'simple', ]
                      [ Domain =&gt; 'example.org', ]
                      [ Headers =&gt; 'from:subject:date:message-id', ]
                      [ Query =&gt; 'dns', ]
                      [ Selector =&gt; 'alpha', ]
                      [ Key =&gt; $private_key, ]
                  );
</pre> <h3><b>parse()</b></h3>
<p>Create a new signature from a DomainKey-Signature header</p>

<pre>  my $sig = Mail::DKIM::DkSignature-&gt;parse(
                  'DomainKey-Signature: a=rsa-sha1; b=yluiJ7+0=; c=nofws'
            );
</pre>
<p>Constructs a signature by parsing the provided DomainKey-Signature header content. You do not have to include the header name (i.e. &quot;DomainKey-Signature:&quot;) but it is recommended, so the header name can be preserved and returned the same way in &quot;<b>as_string()</b>&quot;.</p>
<p>Note: The input to this constructor is in the same format as the output of the as_string method.</p> <h2>METHODS</h2> <h3><b>as_string()</b></h3>
<p>Convert the signature header as a string.</p>

<pre>  print $signature-&gt;as_string . &quot;\n&quot;;
</pre>
<p>outputs</p>

<pre>  DomainKey-Signature: a=rsa-sha1; b=yluiJ7+0=; c=nofws
</pre>
<p>As shown in the example, the as_string method can be used to generate the DomainKey-Signature that gets prepended to a signed message.</p> <h3><b>algorithm()</b></h3>
<p>Get or set the algorithm (a=) field</p>
<p>The algorithm used to generate the signature. Defaults to &quot;rsa-sha1&quot;, an RSA-signed SHA-1 digest.</p> <h3><b>canonicalization()</b></h3>
<p>Get or set the canonicalization (c=) field.</p>

<pre>  $signature-&gt;canonicalization('nofws');
  $signature-&gt;canonicalization('simple');
  $method = $signature-&gt;canonicalization;
</pre>
<p>Message canonicalization (default is &quot;simple&quot;). This informs the verifier of the type of canonicalization used to prepare the message for signing.</p> <h3><b>domain()</b></h3>
<p>Get or set the domain (d=) field.</p>

<pre>  my $d = $signature-&gt;domain;          # gets the domain value
  $signature-&gt;domain('example.org');   # sets the domain value
</pre>
<p>The domain of the signing entity, as specified in the signature. This is the domain that will be queried for the public key.</p> <h3><b>headerlist()</b></h3>
<p>Get or set the signed header fields (h=) field.</p>

<pre>  $signature-&gt;headerlist('a:b:c');
  my $headerlist = $signature-&gt;headerlist;
  my @headers = $signature-&gt;headerlist;
</pre>
<p>Signed header fields. A colon-separated list of header field names that identify the header fields presented to the signing algorithm.</p>
<p>In scalar context, the list of header field names will be returned as a single string, with the names joined together with colons. In list context, the header field names will be returned as a list.</p> <h3><b>identity()</b></h3>
<p>Get the signing identity.</p>

<pre>  my $i = $signature-&gt;identity;
</pre>
<p>In DomainKey signatures, the signing identity is the first address found in the Sender header or the From header. This field is populated by the Verifier when processing a DomainKey signature.</p> <h3><b>identity_source()</b></h3>
<p>Determine which header had the identity.</p>

<pre>  my $source = $signature-&gt;identity_source;
</pre>
<p>If the message is being verified, this method will tell you which of the message headers was used to determine the signature identity. Possible values are &quot;header.sender&quot; and &quot;header.from&quot;.</p> <h3><b>protocol()</b></h3>
<p>Get or set the query methods (q=) field.</p>
<p>A colon-separated list of query methods used to retrieve the public key (default is &quot;dns&quot;).</p> <h3><b>selector()</b></h3>
<p>Get or set the selector (s=) field.</p>
<p>The selector subdivides the namespace for the &quot;d=&quot; (domain) tag.</p> <h3><b>signature()</b></h3>
<p>Get or set the signature data (b=) field.</p>
<p>The signature data. Whitespace is automatically stripped from the returned value.</p> <h2>SEE ALSO</h2>
<p>Mail::DKIM::Signature for DKIM-Signature headers</p> <h2>AUTHORS</h2>
<ul> <li>Jason Long &lt;jason@long.name&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li> <li>Bron Gondwana &lt;brong@fastmailteam.com&gt; (ARC)</li>
</ul> <h2>THANKS</h2>
<p>Work on ensuring that this module passes the ARC test suite was generously sponsored by Valimail (https://www.valimail.com/)</p> <h2>COPYRIGHT AND LICENSE</h2>
<ul> <li>Copyright (C) 2013 by Messiah College</li> <li>Copyright (C) 2010 by Jason Long</li> <li>Copyright (C) 2017 by Standcore LLC</li> <li>Copyright (C) 2020 by FastMail Pty Ltd</li>
</ul>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.6 or, at your option, any later version of Perl 5 you may have available.</p>
