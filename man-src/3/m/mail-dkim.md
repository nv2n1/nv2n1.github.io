---
title: "Mail::DKIM(3)"
name: "mail-dkim"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-dkim/"
description: "Mail::DKIM – Signs/verifies Internet mail with DKIM/DomainKey signatures"
---

<p>Mail::DKIM – Signs/verifies Internet mail with DKIM/DomainKey signatures</p> <h2>VERSION</h2>
<p>version 1.20230212</p> <h2>SYNOPSIS</h2>
<pre><code>  # verify a message
  use Mail::DKIM::Verifier;
  # create a verifier object
  my $dkim = Mail::DKIM::Verifier-&gt;new();
  # read an email from stdin, pass it into the verifier
  while (&lt;STDIN&gt;)
  {
      # remove local line terminators
      chomp;
      s/\015$//;
      # use SMTP line terminators
      $dkim-&gt;PRINT("$_\015\012");
  }
  $dkim-&gt;CLOSE;
  # what is the result of the verify?
  my $result = $dkim-&gt;result;</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the various components of the DKIM and DomainKeys message-signing and verifying standards for Internet mail. It currently tries to implement these specifications:</p>
<dl> 
<dt>RFC4871, for DKIM</dt> 
 
<dt>RFC4870, for DomainKeys</dt> 
 
<dt>draft-ietf-dmarc-arc-protocol-06, for ARC</dt> 

</dl>
<p>The module uses an object-oriented interface. You use one of two different classes, depending on whether you are signing or verifying a message. To sign, use the Mail::DKIM::Signer class. To verify, use the Mail::DKIM::Verifier class. Simple, eh?</p>
<p>Likewise for ARC, use the ARC modules Mail::DKIM::ARC::Signer and Mail::DKIM::ARC::Verifier</p>
<p>If you're sending to test libraries which expect the tags in headers to be sorted, you can set $Mail::DKIM::SORTTAGS to a true value, and all created headers will get sorted keys</p> <h2>SEE ALSO</h2>
<p>Mail::DKIM::Signer, Mail::DKIM::Verifier</p>
<p>Mail::DKIM::ARC::Signer, Mail::DKIM::ARC::Verifier</p>
<p>http://dkimproxy.sourceforge.net/</p>
<p>https://github.com/fastmail/authentication_milter</p> <h2>KNOWN BUGS</h2>
<p>Problems passing `make test' seem to usually point at a faulty DNS configuration on your machine, or something weird about your OpenSSL libraries.</p>
<p>The &quot;author signing policy&quot; component is still under construction. The author signing policy is supposed to identify the practice of the message author, so you could for example reject a message from an author who claims they always sign their messages. See Mail::DKIM::Policy.</p>
<p>Please report bugs to the CPAN RT, or github issue tracker.</p>
<p>https://rt.cpan.org/Public/Dist/Display.html?Name=Mail-DKIM</p>
<p>https://github.com/fastmail/mail-dkim/issues</p> <h2>AUTHORS</h2>
<ul> <li>Jason Long &lt;jason@long.name&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li> <li>Bron Gondwana &lt;brong@fastmailteam.com&gt; (ARC)</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Aaron Thompson &lt;dev@aaront.org&gt;</li> <li>Bron Gondwana &lt;brong@fastmail.fm&gt;</li> <li>Christian Jaeger &lt;ch@christianjaeger.ch&gt;</li> <li>Damien MASCRÉ &lt;damienmascre@free.fr&gt;</li> <li>jasonlong &lt;jasonlong@f38efd27-133c-0410-a3cc-a5f95e9cf04f&gt;</li> <li>José Borges Ferreira &lt;jose.ferreira@bitsighttech.com&gt;</li> <li>Marc Bradshaw &lt;marc@fastmailteam.com&gt;</li> <li>Martijn van de Streek &lt;martijn@vandestreek.net&gt;</li> <li>Martin H. Sluka &lt;martin@sluka.de&gt;</li> <li>Mohammad S Anwar &lt;mohammad.anwar@yahoo.com&gt;</li>
</ul> <h2>THANKS</h2>
<p>Work on ensuring that this module passes the ARC test suite was generously sponsored by Valimail (https://www.valimail.com/)</p> <h2>COPYRIGHT AND LICENSE</h2>
<ul> <li>Copyright (C) 2013 by Messiah College</li> <li>Copyright (C) 2010 by Jason Long</li> <li>Copyright (C) 2017 by Standcore LLC</li> <li>Copyright (C) 2020 by FastMail Pty Ltd</li>
</ul>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.6 or, at your option, any later version of Perl 5 you may have available.</p>
