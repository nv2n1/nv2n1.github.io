---
title: "Mail::DKIM::Signature(3)"
name: "mail-dkim-signature"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-dkim-signature/"
description: "Mail::DKIM::Signature – represents a DKIM-Signature header"
---

<p>Mail::DKIM::Signature – represents a DKIM-Signature header</p> <h2>VERSION</h2>
<p>version 1.20230212</p> <h2>CONSTRUCTORS</h2> <h3><b>new()</b> - create a new signature from parameters</h3>
<pre>  my $signature = Mail::DKIM::Signature-&gt;new(
                      [ Algorithm =&gt; 'rsa-sha1', ]
                      [ Signature =&gt; $base64, ]
                      [ Method =&gt; 'relaxed', ]
                      [ Domain =&gt; 'example.org', ]
                      [ Identity =&gt; 'user@example.org', ]
                      [ Headers =&gt; 'from:subject:date:message-id', ]
                      [ Query =&gt; 'dns', ]
                      [ Selector =&gt; 'alpha', ]
                      [ Timestamp =&gt; time(), ]
                      [ Expiration =&gt; time() + 86400, ]
                  );
</pre> <h3><b>parse()</b> - create a new signature from a DKIM-Signature header</h3>
<pre>  my $sig = Mail::DKIM::Signature-&gt;parse(
                  'DKIM-Signature: a=rsa-sha1; b=yluiJ7+0=; c=relaxed'
            );
</pre>
<p>Constructs a signature by parsing the provided DKIM-Signature header content. You do not have to include the header name (i.e. &quot;DKIM-Signature:&quot;) but it is recommended, so the header name can be preserved and returned the same way in <b>as_string()</b>.</p>
<p>Note: The input to this constructor is in the same format as the output of the as_string method.</p> <h2>METHODS</h2> <h3><b>algorithm()</b> - get or set the algorithm (a=) field</h3>
<p>The algorithm used to generate the signature. Should be either &quot;rsa-sha1&quot;, an RSA-signed SHA-1 digest, or &quot;rsa-sha256&quot;, an RSA-signed SHA-256 digest.</p>
<p>See also <b>hash_algorithm()</b>.</p> <h3><b>as_string()</b> - the signature header as a string</h3>
<pre>  print $signature-&gt;as_string . &quot;\n&quot;;
</pre>
<p>outputs</p>

<pre>  DKIM-Signature: a=rsa-sha1; b=yluiJ7+0=; c=relaxed
</pre>
<p>As shown in the example, the as_string method can be used to generate the DKIM-Signature that gets prepended to a signed message.</p> <h3><b>as_string_without_data()</b> - signature without the signature data</h3>
<pre>  print $signature-&gt;as_string_without_data . &quot;\n&quot;;
</pre>
<p>outputs</p>

<pre>  DKIM-Signature: a=rsa-sha1; b=; c=relaxed
</pre>
<p>This is similar to the <b>as_string()</b> method, but it always excludes the &quot;data&quot; part. This is used by the DKIM canonicalization methods, which require incorporating this part of the signature into the signed message.</p> <h3><b>body_count()</b> - get or set the body count (l=) field</h3>
<pre>  my $i = $signature-&gt;body_count;
</pre>
<p>Informs the verifier of the number of bytes in the body of the email included in the cryptographic hash, starting from 0 immediately following the CRLF preceding the body. Also known as the l= tag.</p>
<p>When creating a signature, this tag may be either omitted, or set after the selected canonicalization system has received the entire message body (but before it canonicalizes the DKIM-Signature).</p> <h3><b>body_hash()</b> - get or set the body hash (bh=) field</h3>
<pre>  my $bh = $signature-&gt;body_hash;
</pre>
<p>The hash of the body part of the message. Whitespace is ignored in this value. This tag is required.</p>
<p>When accessing this value, whitespace is stripped from the tag for you.</p> <h3><b>canonicalization()</b> - get or set the canonicalization (c=) field</h3>
<pre>  $signature-&gt;canonicalization('relaxed', 'simple');
  ($header, $body) = $signature-&gt;canonicalization;
</pre>
<p>Message canonicalization (default is &quot;simple/simple&quot;). This informs the verifier of the type of canonicalization used to prepare the message for signing.</p>
<p>In scalar context, this returns header/body canonicalization as a single string separated by /. In list context, it returns a two element array, containing first the header canonicalization, then the body.</p> <h3><b>data()</b> - get or set the signature data (b=) field</h3>
<pre>  my $base64 = $signature-&gt;data;
  $signature-&gt;data($base64);
</pre>
<p>The signature data. Whitespace is automatically stripped from the returned value. The data is Base64-encoded.</p> <h3><b>domain()</b> - get or set the domain (d=) field</h3>
<pre>  my $d = $signature-&gt;domain;          # gets the domain value
  $signature-&gt;domain('example.org');   # sets the domain value
</pre>
<p>The domain of the signing entity, as specified in the signature. This is the domain that will be queried for the public key.</p>
<p>If using an &quot;internationalized domain name&quot;, the domain name must be converted to ASCII (following section 4.1 of RFC 3490) before passing it to this method.</p> <h3><b>expiration()</b> - get or set the signature expiration (x=) field</h3>
<p>Signature expiration (default is undef, meaning no expiration). The signature expiration, if defined, is an unsigned integer identifying the standard Unix seconds-since-1970 time when the signature will expire.</p> <h3><b>get_public_key()</b> - fetches the public key referenced by this signature</h3>
<pre>  my $pubkey = $signature-&gt;get_public_key;
</pre>
<p>Public key to fetch is determined by the protocol, selector, and domain fields.</p>
<p>This method caches the result of the fetch, so subsequent calls will not require additional DNS queries.</p>
<p>This method will &quot;die&quot; if an error occurs.</p> <h3><b>get_tag()</b> - access the raw value of a tag in this signature</h3>
<pre>  my $raw_identity = $signature-&gt;get_tag('i');
</pre>
<p>Use this method to access a tag not already supported by Mail::DKIM, or if you want to bypass decoding of the value by Mail::DKIM.</p>
<p>For example, the raw i= (identity) tag is encoded in quoted-printable form. If you use the <b>identity()</b> method, Mail::DKIM will decode from quoted-printable before returning the value. But if you use get_tag('i'), you can access the encoded quoted-printable form of the value.</p> <h3><b>hash_algorithm()</b> - access the hash algorithm specified in this signature</h3>
<pre>  my $hash = $signature-&gt;hash_algorithm;
</pre>
<p>Determines what hashing algorithm is used as part of the signature's specified algorithm.</p>
<p>For algorithm &quot;rsa-sha1&quot;, the hash algorithm is &quot;sha1&quot;. Likewise, for algorithm &quot;rsa-sha256&quot;, the hash algorithm is &quot;sha256&quot;. If the algorithm is not recognized, undef is returned.</p> <h3><b>headerlist()</b> - get or set the signed header fields (h=) field</h3>
<pre>  $signature-&gt;headerlist('a:b:c');
  my $headerlist = $signature-&gt;headerlist;
  my @headers = $signature-&gt;headerlist;
</pre>
<p>Signed header fields. A colon-separated list of header field names that identify the header fields presented to the signing algorithm.</p>
<p>In scalar context, the list of header field names will be returned as a single string, with the names joined together with colons. In list context, the header field names will be returned as a list.</p> <h3><b>identity()</b> - get or set the signing identity (i=) field</h3>
<pre>  my $i = $signature-&gt;identity;
</pre>
<p>Identity of the user or agent on behalf of which this message is signed. The identity has an optional local part, followed by &quot;@&quot;, then a domain name. The domain name should be the same as or a subdomain of the domain returned by the &quot;domain&quot; method.</p>
<p>Ideally, the identity should match the identity listed in the From: header, or the Sender: header, but this is not required to have a valid signature. Whether the identity used is &quot;authorized&quot; to sign for the given message is not determined here.</p>
<p>If using an &quot;internationalized domain name&quot;, the domain name must be converted to ASCII (following section 4.1 of RFC 3490) before passing it to this method.</p>
<p>Identity values are encoded in the signature in quoted-printable format. Using this method will translate to/from quoted-printable as necessary. If you want the raw quoted-printable version of the identity, use $signature-&gt;get_tag('i').</p> <h3><b>key()</b> - get or set the private key object</h3>
<pre>  my $key = $signature-&gt;key;
  $signature-&gt;key(Mail::DKIM::PrivateKey-&gt;load(File =&gt; 'private.key'));
</pre>
<p>The private key is used for signing messages. It is not used for verifying messages.</p>
<p>The key object can be any object that implements the <b>sign_digest()</b> method. (Providing your own object can be useful if your actual keys are stored out-of-process.)</p> <h3><b>method()</b> - get or set the canonicalization (c=) field</h3>
<p>Message canonicalization (default is &quot;simple&quot;). This informs the verifier of the type of canonicalization used to prepare the message for signing.</p> <h3><b>protocol()</b> - get or set the query methods (q=) field</h3>
<p>A colon-separated list of query methods used to retrieve the public key (default is &quot;dns&quot;). Each query method is of the form &quot;type[/options]&quot;, where the syntax and semantics of the options depends on the type.</p> <h3><b>result()</b> - get or set the verification result</h3>
<pre>  my $result = $signature-&gt;result;
  $signature-&gt;result('pass');
  # to set the result with details
  $signature-&gt;result('invalid', 'no public key');
</pre> <h3><b>result_detail()</b> - access the result, plus details if available</h3>
<pre>  my $detail = $signature-&gt;result_detail;
</pre>
<p>An explanation of possible detail messages can be found in the documentation for &quot;<b>result_detail()</b>&quot; in Mail::DKIM::Verifier.</p> <h3><b>selector()</b> - get or set the selector (s=) field</h3>
<p>The selector subdivides the namespace for the &quot;d=&quot; (domain) tag.</p> <h3><b>prettify()</b> - alters the signature to look &quot;nicer&quot; as an email header</h3>
<pre>  $signature-&gt;prettify;
</pre>
<p>This method may alter the signature in a way that breaks signatures, so it should be done ONLY when the signature is being generated, BEFORE being fed to the canonicalization algorithm.</p>
<p>See also <b>prettify_safe()</b>, which will not break signatures.</p> <h3><b>prettify_safe()</b> - same as <b>prettify()</b> but only touches the b= part</h3>
<pre>  $signature-&gt;prettify_safe;
</pre>
<p>This method will not break the signature, but it only affects the b= part of the signature.</p> <h3><b>timestamp()</b> - get or set the signature timestamp (t=) field</h3>
<p>Signature timestamp (default is undef, meaning unknown creation time). This is the time that the signature was created. The value is an unsigned integer identifying the number of standard Unix seconds-since-1970.</p> <h3><b>version()</b> - get or set the DKIM specification version (v=) field</h3>
<p>This is the version of the DKIM specification that applies to this signature record.</p> <h2>SEE ALSO</h2>
<p>Mail::DKIM::DkSignature for DomainKey-Signature headers</p> <h2>AUTHORS</h2>
<ul> <li>Jason Long &lt;jason@long.name&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li> <li>Bron Gondwana &lt;brong@fastmailteam.com&gt; (ARC)</li>
</ul> <h2>THANKS</h2>
<p>Work on ensuring that this module passes the ARC test suite was generously sponsored by Valimail (https://www.valimail.com/)</p> <h2>COPYRIGHT AND LICENSE</h2>
<ul> <li>Copyright (C) 2013 by Messiah College</li> <li>Copyright (C) 2010 by Jason Long</li> <li>Copyright (C) 2017 by Standcore LLC</li> <li>Copyright (C) 2020 by FastMail Pty Ltd</li>
</ul>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.6 or, at your option, any later version of Perl 5 you may have available.</p>
