---
title: "Mail::DKIM::SignerPolicy(3)"
name: "mail-dkim-signerpolicy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-dkim-signerpolicy/"
description: "Mail::DKIM::SignerPolicy – determines signing parameters for a message"
---

<p>Mail::DKIM::SignerPolicy – determines signing parameters for a message</p> <h2>VERSION</h2>
<p>version 1.20230212</p> <h2>DESCRIPTION</h2>
<p>A &quot;signer policy&quot; is an object, class, or function used by Mail::DKIM::Signer to determine what signatures to add to the current message. To take advantage of signer policies, create your own Perl class that extends the Mail::DKIM::SignerPolicy class. The only method you need to implement is the <b>apply()</b> method.</p>
<p>The <b>apply()</b> method takes as a parameter the Mail::DKIM::Signer object. Using this object, it can determine some properties of the message (e.g. what the From: address or Sender: address is). Then it sets various signer properties as desired. The <b>apply()</b> method should return a nonzero value if the message should be signed. If a false value is returned, then the message is &quot;skipped&quot; (i.e. not signed).</p>
<p>Here is an example of a policy that always returns the same values:</p>

<pre>  package MySignerPolicy;
  use base 'Mail::DKIM::SignerPolicy';
  sub apply
  {
      my $self = shift;
      my $signer = shift;
  
      $signer-&gt;algorithm('rsa-sha1');
      $signer-&gt;method('relaxed');
      $signer-&gt;domain('example.org');
      $signer-&gt;selector('selector1');
      $signer-&gt;key_file('private.key');
  
      return 1;
  }
</pre>
<p>To use this policy, simply specify the name of the class as the Policy parameter...</p>

<pre>  my $dkim = Mail::DKIM::Signer-&gt;new(
                  Policy =&gt; 'MySignerPolicy',
             );
</pre> <h2>ADVANCED</h2>
<p>You can also have the policy actually build the signature for the Signer to use. To do this, call the signer's <b>add_signature()</b> method from within your <b>apply()</b> callback. E.g.,</p>

<pre>  sub apply
  {
      my $self = shift;
      my $signer = shift;
  
      $signer-&gt;add_signature(
              new Mail::DKIM::Signature(
                  Algorithm =&gt; $signer-&gt;algorithm,
                  Method =&gt; $signer-&gt;method,
                  Headers =&gt; $signer-&gt;headers,
                  Domain =&gt; $signer-&gt;domain,
                  Selector =&gt; $signer-&gt;selector,
              ));
      return;
  }
</pre>
<p>Again, if you do not want any signatures, return zero or undef. If you use <b>add_signature()</b> to create a signature, the default signature will not be created, even if you return nonzero.</p> <h2>AUTHORS</h2>
<ul> <li>Jason Long &lt;jason@long.name&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li> <li>Bron Gondwana &lt;brong@fastmailteam.com&gt; (ARC)</li>
</ul> <h2>THANKS</h2>
<p>Work on ensuring that this module passes the ARC test suite was generously sponsored by Valimail (https://www.valimail.com/)</p> <h2>COPYRIGHT AND LICENSE</h2>
<ul> <li>Copyright (C) 2013 by Messiah College</li> <li>Copyright (C) 2010 by Jason Long</li> <li>Copyright (C) 2017 by Standcore LLC</li> <li>Copyright (C) 2020 by FastMail Pty Ltd</li>
</ul>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.6 or, at your option, any later version of Perl 5 you may have available.</p>
