---
title: "Mail::DKIM::Signer(3)"
name: "mail-dkim-signer"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-dkim-signer/"
description: "Mail::DKIM::Signer – generates a DKIM signature for a message"
---

<p>Mail::DKIM::Signer – generates a DKIM signature for a message</p> <h2>VERSION</h2>
<p>version 1.20230212</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::DKIM::Signer;
  use Mail::DKIM::TextWrap;  #recommended
  # create a signer object
  my $dkim = Mail::DKIM::Signer-&gt;new(
                  Algorithm =&gt; 'rsa-sha1',
                  Method =&gt; 'relaxed',
                  Domain =&gt; 'example.org',
                  Selector =&gt; 'selector1',
                  KeyFile =&gt; 'private.key',
                  Headers =&gt; 'x-header:x-header2',
             );
  # read an email from a file handle
  $dkim-&gt;load(*STDIN);
  # or read an email and pass it into the signer, one line at a time
  while (&lt;STDIN&gt;)
  {
      # remove local line terminators
      chomp;
      s/\015$//;
      # use SMTP line terminators
      $dkim-&gt;PRINT("$_\015\012");
  }
  $dkim-&gt;CLOSE;
  # what is the signature result?
  my $signature = $dkim-&gt;signature;
  print $signature-&gt;as_string;</code></pre><h2>DESCRIPTION</h2>
<p>This class is the part of Mail::DKIM responsible for generating signatures for a given message. You create an object of this class, specifying the parameters of the signature you wish to create, or specifying a callback function so that the signature parameters can be determined later. Next, you feed it the entire message using &quot;<b>PRINT()</b>&quot;, completing with &quot;<b>CLOSE()</b>&quot;. Finally, use the &quot;<b>signatures()</b>&quot; method to access the generated signatures.</p> <h3>Pretty Signatures</h3>
<p>Mail::DKIM includes a signature-wrapping module (which inserts linebreaks into the generated signature so that it looks nicer in the resulting message. To enable this module, simply call</p>

<pre>  use Mail::DKIM::TextWrap;
</pre>
<p>in your program before generating the signature.</p> <h2>CONSTRUCTOR</h2> <h3><b>new()</b></h3>
<p>Construct an object-oriented signer.</p>

<pre>  # create a signer using the default policy
  my $dkim = Mail::DKIM::Signer-&gt;new(
                  Algorithm =&gt; 'rsa-sha1',
                  Method =&gt; 'relaxed',
                  Domain =&gt; 'example.org',
                  Selector =&gt; 'selector1',
                  KeyFile =&gt; 'private.key',
                  Headers =&gt; 'x-header:x-header2',
             );
  # create a signer using a custom policy
  my $dkim = Mail::DKIM::Signer-&gt;new(
                  Policy =&gt; $policyfn,
             );
</pre>
<p>The &quot;default policy&quot; is to create a DKIM signature using the specified parameters, but only if the message's sender matches the domain. The following parameters can be passed to this <b>new()</b> method to influence the resulting signature: Algorithm, Method, Domain, Selector, KeyFile, Identity, Timestamp, Expiration.</p>
<p>If you want different behavior, you can provide a &quot;signer policy&quot; instead. A signer policy is a subroutine or class that determines signature parameters after the message's headers have been parsed. See the section &quot;SIGNER POLICIES&quot; below for more information.</p>
<p>See Mail::DKIM::SignerPolicy for more information about policy objects.</p>
<p>In addition to the parameters demonstrated above, the following are recognized:</p>
<dl> 
<dt>Key</dt> 
<dd>rather than using &quot;KeyFile&quot;, use &quot;Key&quot; to use an already-loaded Mail::DKIM::PrivateKey object.</dd> 
<dt>Headers</dt> 
<dd>A colon separated list of headers to sign, this is added to the list of default headers as shown in in the DKIM specification. <p>For each specified header all headers of that type which are present in the message will be signed, but we will not oversign or sign headers which are not present.</p> <p>If you require greater control over signed headers please use the <b>extended_headers()</b> method instead.</p> <p>The list of headers signed by default is as follows</p>  <pre>    From Sender Reply-To Subject Date
    Message-ID To Cc MIME-Version
    Content-Type Content-Transfer-Encoding Content-ID Content-Description
    Resent-Date Resent-From Resent-Sender Resent-To Resent-cc
    Resent-Message-ID
    In-Reply-To References
    List-Id List-Help List-Unsubscribe List-Subscribe
    List-Post List-Owner List-Archive
    </pre> </dd>
</dl> <h2>METHODS</h2> <h3><b>PRINT()</b></h3>
<p>Feed part of the message to the signer.</p>

<pre>  $dkim-&gt;PRINT(&quot;a line of the message\015\012&quot;);
</pre>
<p>Feeds content of the message being signed into the signer. The API is designed this way so that the entire message does NOT need to be read into memory at once.</p>
<p>Please note that although the <b>PRINT()</b> method expects you to use SMTP-style line termination characters, you should NOT use the SMTP-style dot-stuffing technique described in RFC 2821 section 4.5.2. Nor should you use a &lt;CR&gt;&lt;LF&gt;.&lt;CR&gt;&lt;LF&gt; sequence to terminate the message.</p> <h3><b>CLOSE()</b></h3>
<p>Call this when finished feeding in the message.</p>

<pre>  $dkim-&gt;CLOSE;
</pre>
<p>This method finishes the canonicalization process, computes a hash, and generates a signature.</p> <h3><b>extended_headers()</b></h3>
<p>This method overrides the headers to be signed and allows more control than is possible with the Headers property in the constructor.</p>
<p>The method expects a HashRef to be passed in.</p>
<p>The Keys are the headers to sign, and the values are either the number of headers of that type to sign, or the special values '*' and '+'.</p>
<p>* will sign ALL headers of that type present in the message.</p>
<p>+ will sign ALL + 1 headers of that type present in the message to prevent additional headers being added.</p>
<p>You may override any of the default headers by including them in the hashref, and disable them by giving them a 0 value.</p>
<p>Keys are case insensitive with the values being added upto the highest value.</p>

<pre>    Headers =&gt; {
        'X-test'  =&gt; '*',
        'x-test'  =&gt; '1',
        'Subject' =&gt; '+',
        'Sender'  =&gt; 0,
    },
</pre> <h3><b>add_signature()</b></h3>
<p>Used by signer policy to create a new signature.</p>

<pre>  $dkim-&gt;add_signature(new Mail::DKIM::Signature(...));
</pre>
<p>Signer policies can use this method to specify complete parameters for the signature to add, including what type of signature. For more information, see Mail::DKIM::SignerPolicy.</p> <h3><b>algorithm()</b></h3>
<p>Get or set the selected algorithm.</p>

<pre>  $alg = $dkim-&gt;algorithm;
  $dkim-&gt;algorithm('rsa-sha1');
</pre> <h3><b>domain()</b></h3>
<p>Get or set the selected domain.</p>

<pre>  $alg = $dkim-&gt;domain;
  $dkim-&gt;domain('example.org');
</pre> <h3><b>load()</b></h3>
<p>Load the entire message from a file handle.</p>

<pre>  $dkim-&gt;load($file_handle);
</pre>
<p>Reads a complete message from the designated file handle, feeding it into the signer. The message must use &lt;CRLF&gt; line terminators (same as the SMTP protocol).</p> <h3><b>headers()</b></h3>
<p>Determine which headers to put in signature.</p>

<pre>  my $headers = $dkim-&gt;headers;
</pre>
<p>This is a string containing the names of the header fields that will be signed, separated by colons.</p> <h3><b>key()</b></h3>
<p>Get or set the private key object.</p>

<pre>  my $key = $dkim-&gt;key;
  $dkim-&gt;key(Mail::DKIM::PrivateKey-&gt;load(File =&gt; 'private.key'));
</pre>
<p>The key object can be any object that implements the <b>sign_digest()</b> method. (Providing your own object can be useful if your actual keys are stored out-of-process.)</p>
<p>If you use this method to specify a private key, do not use &quot;<b>key_file()</b>&quot;.</p> <h3><b>key_file()</b></h3>
<p>Get or set the filename containing the private key.</p>

<pre>  my $filename = $dkim-&gt;key_file;
  $dkim-&gt;key_file('private.key');
</pre>
<p>If you use this method to specify a private key file, do not use &quot;<b>key()</b>&quot;.</p> <h3><b>method()</b></h3>
<p>Get or set the selected canonicalization method.</p>

<pre>  $alg = $dkim-&gt;method;
  $dkim-&gt;method('relaxed');
</pre> <h3><b>message_originator()</b></h3>
<p>Access the &quot;From&quot; header.</p>

<pre>  my $address = $dkim-&gt;message_originator;
</pre>
<p>Returns the &quot;originator address&quot; found in the message, as a Mail::Address object. This is typically the (first) name and email address found in the From: header. If there is no From: header, then an empty Mail::Address object is returned.</p>
<p>To get just the email address part, do:</p>

<pre>  my $email = $dkim-&gt;message_originator-&gt;address;
</pre>
<p>See also &quot;<b>message_sender()</b>&quot;.</p> <h3><b>message_sender()</b></h3>
<p>Access the &quot;From&quot; or &quot;Sender&quot; header.</p>

<pre>  my $address = $dkim-&gt;message_sender;
</pre>
<p>Returns the &quot;sender&quot; found in the message, as a Mail::Address object. This is typically the (first) name and email address found in the Sender: header. If there is no Sender: header, it is the first name and email address in the From: header. If neither header is present, then an empty Mail::Address object is returned.</p>
<p>To get just the email address part, do:</p>

<pre>  my $email = $dkim-&gt;message_sender-&gt;address;
</pre>
<p>The &quot;sender&quot; is the mailbox of the agent responsible for the actual transmission of the message. For example, if a secretary were to send a message for another person, the &quot;sender&quot; would be the secretary and the &quot;originator&quot; would be the actual author.</p> <h3><b>selector()</b></h3>
<p>Get or set the current key selector.</p>

<pre>  $alg = $dkim-&gt;selector;
  $dkim-&gt;selector('alpha');
</pre> <h3><b>signature()</b></h3>
<p>Access the generated signature object.</p>

<pre>  my $signature = $dkim-&gt;signature;
</pre>
<p>Returns the generated signature. The signature is an object of type Mail::DKIM::Signature. If multiple signatures were generated, this method returns the last one.</p>
<p>The signature (as text) should be <b>prepended</b> to the message to make the resulting message. At the very least, it should precede any headers that were signed.</p> <h3><b>signatures()</b></h3>
<p>Access list of generated signature objects.</p>

<pre>  my @signatures = $dkim-&gt;signatures;
</pre>
<p>Returns all generated signatures, as a list.</p> <h2>SIGNER POLICIES</h2>
<p>The <b>new()</b> constructor takes an optional Policy argument. This can be a Perl object or class with an <b>apply()</b> method, or just a simple subroutine reference. The method/subroutine will be called with the signer object as an argument. The policy is responsible for checking the message and specifying signature parameters. The policy must return a nonzero value to create the signature, otherwise no signature will be created. E.g.,</p>

<pre>  my $policyfn = sub {
      my $dkim = shift;
      # specify signature parameters
      $dkim-&gt;algorithm('rsa-sha1');
      $dkim-&gt;method('relaxed');
      $dkim-&gt;domain('example.org');
      $dkim-&gt;selector('mx1');
      # return true value to create the signature
      return 1;
  };
</pre>
<p>Or the policy object can actually create the signature, using the add_signature method within the policy object. If you add a signature, you do not need to return a nonzero value. This mechanism can be utilized to create multiple signatures, or to create the older DomainKey-style signatures.</p>

<pre>  my $policyfn = sub {
      my $dkim = shift;
      $dkim-&gt;add_signature(
              new Mail::DKIM::Signature(
                      Algorithm =&gt; 'rsa-sha1',
                      Method =&gt; 'relaxed',
                      Headers =&gt; $dkim-&gt;headers,
                      Domain =&gt; 'example.org',
                      Selector =&gt; 'mx1',
              ));
      $dkim-&gt;add_signature(
              new Mail::DKIM::DkSignature(
                      Algorithm =&gt; 'rsa-sha1',
                      Method =&gt; 'nofws',
                      Headers =&gt; $dkim-&gt;headers,
                      Domain =&gt; 'example.org',
                      Selector =&gt; 'mx1',
              ));
      return;
  };
</pre>
<p>If no policy is specified, the default policy is used. The default policy signs every message using the domain, algorithm, method, and selector specified in the <b>new()</b> constructor.</p> <h2>SEE ALSO</h2>
<p>Mail::DKIM::SignerPolicy</p> <h2>AUTHORS</h2>
<ul> <li>Jason Long &lt;jason@long.name&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li> <li>Bron Gondwana &lt;brong@fastmailteam.com&gt; (ARC)</li>
</ul> <h2>THANKS</h2>
<p>Work on ensuring that this module passes the ARC test suite was generously sponsored by Valimail (https://www.valimail.com/)</p> <h2>COPYRIGHT AND LICENSE</h2>
<ul> <li>Copyright (C) 2013 by Messiah College</li> <li>Copyright (C) 2010 by Jason Long</li> <li>Copyright (C) 2017 by Standcore LLC</li> <li>Copyright (C) 2020 by FastMail Pty Ltd</li>
</ul>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.6 or, at your option, any later version of Perl 5 you may have available.</p>
