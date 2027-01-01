---
title: "Mail::DKIM::ARC::Verifier(3)"
name: "mail-dkim-arc-verifier"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-dkim-arc-verifier/"
description: "Mail::DKIM::ARC::Verifier – verifies an ARC-Sealed message"
---

<p>Mail::DKIM::ARC::Verifier – verifies an ARC-Sealed message</p> <h2>VERSION</h2>
<p>version 1.20230212</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::DKIM::ARC::Verifier;
  # create a verifier object
  my $arc = Mail::DKIM::ARC::Verifier-&gt;new();
  # read an email from a file handle
  $arc-&gt;load(*STDIN);
  # or read an email and pass it into the verifier, incrementally
  while (&lt;STDIN&gt;)
  {
      # remove local line terminators
      chomp;
      s/\015$//;
      # use SMTP line terminators
      $arc-&gt;PRINT("$_\015\012");
  }
  $arc-&gt;CLOSE;
  # what is the result of the verify?
  my $result = $arc-&gt;result;
  # print the results for all the message-signatures and seals on the message
  foreach my $signature ($arc-&gt;signatures)
  {
      print $signature-&gt;prefix() . ' v=' . $signature-&gt;instance .
                                     ' ' . $signature-&gt;result_detail . "\n";
  }
  # example output.  Note that to pass, only the MOST RECENT ARC-Message-Signature
  # must match, because other steps may have modified the signature.  What matters
  # is that all ARC-Seals pass, and the most recent ARC-Message-Signature passes.</code></pre><h2>DESCRIPTION</h2>
<p>The verifier object allows an email message to be scanned for ARC seals and their associated signatures to be verified. The verifier tracks the state of the message as it is read into memory. When the message has been completely read, the signatures are verified and the results of the verification can be accessed.</p>
<p>To use the verifier, first create the verifier object. Then start &quot;feeding&quot; it the email message to be verified. When all the _headers_ have been read, the verifier:</p>

<pre> 1. checks whether any ARC signatures were found
 2. queries for the public keys needed to verify the signatures
 3. sets up the appropriate algorithms and canonicalization objects
 4. canonicalizes the headers and computes the header hash
</pre>
<p>Then, when the _body_ of the message has been completely fed into the verifier, the body hash is computed and the signatures are verified.</p>
<p>The results of the verification can be checked with &quot;<b>result()</b>&quot; or &quot;<b>signatures()</b>&quot;.</p>
<p>The final result is calculated by the algorithm layed out in https://tools.ietf.org/html/draft-ietf-dmarc-arc-protocol-06 - if ALL ARC-Seal headers pass and the highest index (i=) ARC-Message-Signature passes, then the seal is intact.</p> <h2>CONSTRUCTOR</h2> <h3><b>new()</b></h3>
<p>Constructs an object-oriented verifier.</p>

<pre>  my $arc = Mail::DKIM::ARC::Verifier-&gt;new();
  my $arc = Mail::DKIM::ARC::Verifier-&gt;new(%options);
</pre>
<p>The only options supported at this time are:</p>
<dl> 
<dt>AS_Canonicalization</dt> 
<dd>if specified, the canonicalized message for the ARC-Seal is written to the referenced string or file handle.</dd> 
<dt>AMA_Canonicalization</dt> 
<dd>if specified, the canonicalized message for the ARC-Message-Signature is written to the referenced string or file handle.</dd> 
<dt>Strict</dt> 
<dd>If true, rejects sha1 hashes and signing keys shorter than 1024 bits.</dd>
</dl> <h2>METHODS</h2> <h3><b>PRINT()</b></h3>
<p>Feeds part of the message to the verifier.</p>

<pre>  $arc-&gt;PRINT(&quot;a line of the message\015\012&quot;);
  $arc-&gt;PRINT('more of');
  $arc-&gt;PRINT(&quot; the message\015\012bye\015\012&quot;);
</pre>
<p>Feeds content of the message being verified into the verifier. The API is designed this way so that the entire message does NOT need to be read into memory at once.</p>
<p>Please note that although the <b>PRINT()</b> method expects you to use SMTP-style line termination characters, you should NOT use the SMTP-style dot-stuffing technique described in RFC 2821 section 4.5.2. Nor should you use a &lt;CR&gt;&lt;LF&gt;.&lt;CR&gt;&lt;LF&gt; sequence to terminate the message.</p> <h3><b>CLOSE()</b></h3>
<p>Call this when finished feeding in the message.</p>

<pre>  $arc-&gt;CLOSE;
</pre>
<p>This method finishes the canonicalization process, computes a hash, and verifies the signature.</p> <h3><b>load()</b></h3>
<p>Load the entire message from a file handle.</p>

<pre>  $arc-&gt;load($file_handle);
</pre>
<p>Reads a complete message from the designated file handle, feeding it into the verifier. The message must use &lt;CRLF&gt; line terminators (same as the SMTP protocol).</p> <h3><b>message_originator()</b></h3>
<p>Access the &quot;From&quot; header.</p>

<pre>  my $address = $arc-&gt;message_originator;
</pre>
<p>Returns the &quot;originator address&quot; found in the message, as a Mail::Address object. This is typically the (first) name and email address found in the From: header. If there is no From: header, then an empty Mail::Address object is returned.</p>
<p>To get just the email address part, do:</p>

<pre>  my $email = $arc-&gt;message_originator-&gt;address;
</pre>
<p>See also &quot;<b>message_sender()</b>&quot;.</p> <h3><b>message_sender()</b></h3>
<p>Access the &quot;From&quot; or &quot;Sender&quot; header.</p>

<pre>  my $address = $arc-&gt;message_sender;
</pre>
<p>Returns the &quot;sender&quot; found in the message, as a Mail::Address object. This is typically the (first) name and email address found in the Sender: header. If there is no Sender: header, it is the first name and email address in the From: header. If neither header is present, then an empty Mail::Address object is returned.</p>
<p>To get just the email address part, do:</p>

<pre>  my $email = $arc-&gt;message_sender-&gt;address;
</pre>
<p>The &quot;sender&quot; is the mailbox of the agent responsible for the actual transmission of the message. For example, if a secretary were to send a message for another person, the &quot;sender&quot; would be the secretary and the &quot;originator&quot; would be the actual author.</p> <h3><b>result()</b></h3>
<p>Access the result of the verification.</p>

<pre>  my $result = $arc-&gt;result;
</pre>
<p>Gives the result of the verification. The following values are possible:</p>
<dl> 
<dt>pass</dt> 
<dd>Returned if a valid ARC chain was found, with all the ARC-Seals passing, and the most recent (highest index) ARC-Message-Signature passing.</dd> 
<dt>fail</dt> 
<dd>Returned if any ARC-Seal failed, or if the ARC-Message-Signature failed. Will also be a fail if there is a DNS temporary failure, which is a known flaw in this version of the ARC::Verifier. Future versions may reject this message outright (4xx) and ask the sender to attempt delivery later to avoid creating a broken chain. There is no temperror for ARC, as it doesn't make sense to sign a chain with temperror in it or every spammer would just use one of those.</dd> 
<dt>invalid</dt> 
<dd>Returned if a ARC-Seal could not be checked because of a problem in the signature itself or the public key record. I.e. the signature could not be processed.</dd> 
<dt>none</dt> 
<dd>Returned if no ARC-* headers were found.</dd>
</dl> <h3><b>result_detail()</b></h3>
<p>Access the result, plus details if available.</p>

<pre>  my $detail = $dkim-&gt;result_detail;
</pre>
<p>The detail is constructed by taking the result (e.g. &quot;pass&quot;, &quot;fail&quot;, &quot;invalid&quot; or &quot;none&quot;) and appending any details provided by the verification process for the topmost ARC-Seal in parenthesis.</p>
<p>The following are possible results from the <b>result_detail()</b> method:</p>

<pre>  pass
  fail (bad RSA signature)
  fail (OpenSSL error: ...)
  fail (message has been altered)
  fail (body has been altered)
  invalid (bad instance)
  invalid (invalid domain in d tag)
  invalid (missing q tag)
  invalid (missing d tag)
  invalid (missing s tag)
  invalid (unsupported version 0.1)
  invalid (unsupported algorithm ...)
  invalid (unsupported canonicalization ...)
  invalid (unsupported query protocol ...)
  invalid (signature is expired)
  invalid (public key: not available)
  invalid (public key: unknown query type ...)
  invalid (public key: syntax error)
  invalid (public key: unsupported version)
  invalid (public key: unsupported key type)
  invalid (public key: missing p= tag)
  invalid (public key: invalid data)
  invalid (public key: does not support email)
  invalid (public key: does not support hash algorithm 'sha1')
  invalid (public key: does not support signing subdomains)
  invalid (public key: revoked)
  invalid (public key: granularity mismatch)
  invalid (public key: granularity is empty)
  invalid (public key: OpenSSL error: ...)
  none
</pre> <h3><b>signatures()</b></h3>
<p>Access all of this message's signatures.</p>

<pre>  my @all_signatures = $arc-&gt;signatures;
</pre>
<p>Use $signature-&gt;result or $signature-&gt;result_detail to access the verification results of each signature.</p>
<p>Use $signature-&gt;instance and $signature-&gt;prefix to find the instance and header-name for each signature.</p> <h2>AUTHORS</h2>
<ul> <li>Jason Long &lt;jason@long.name&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li> <li>Bron Gondwana &lt;brong@fastmailteam.com&gt; (ARC)</li>
</ul> <h2>THANKS</h2>
<p>Work on ensuring that this module passes the ARC test suite was generously sponsored by Valimail (https://www.valimail.com/)</p> <h2>COPYRIGHT AND LICENSE</h2>
<ul> <li>Copyright (C) 2013 by Messiah College</li> <li>Copyright (C) 2010 by Jason Long</li> <li>Copyright (C) 2017 by Standcore LLC</li> <li>Copyright (C) 2020 by FastMail Pty Ltd</li>
</ul>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.6 or, at your option, any later version of Perl 5 you may have available.</p>
