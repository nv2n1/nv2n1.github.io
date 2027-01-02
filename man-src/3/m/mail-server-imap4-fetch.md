---
title: "Mail::Server::IMAP4::Fetch(3)"
name: "mail-server-imap4-fetch"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-server-imap4-fetch/"
description: "Mail::Server::IMAP4::Fetch – message info for IMAP protocol speed-up"
---

<p>Mail::Server::IMAP4::Fetch – message info for IMAP protocol speed-up</p> <h2>SYNOPSIS</h2>
<pre><code>  my $imap = Mail::Server::IMAP4::Fetch-&gt;new($msg);
  print $imap-&gt;fetchBody(1);   # for FETCH BODYSTRUCTURE
  print $imap-&gt;fetchBody;      # for FETCH BODY
  print $imap-&gt;fetchEnvelope;  # for FETCH ENVELOPE
  print $imap-&gt;fetchSize;</code></pre><h2>DESCRIPTION</h2>
<p>Create a new object hierarchy, which contains information to capture the most important details about the message. The object can be used to speed-up IMAP-server implementations, as Mail::Box::Netzwert.</p>
<p>The object used here is a simplified representation of a Mail::Box::Message object. It does not maintain headers and does not refer to the folder. It only works with messages stored in a file. Therefore, this object can be frozen by Storable if you want to.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>$class-&gt;<b>new</b>( &lt;$message|$part&gt;, %options )</dt> 
<dd>   <pre> -Option      --Default
  md5checksums  0
    </pre> </dd>
</dl> <dl> 
<dt>md5checksums =&gt; BOOLEAN</dt> 

</dl>  <h3>Attributes</h3>
<dl> 
<dt>$obj-&gt;<b>bodyLocation</b>()</dt> 
 
<dt>$obj-&gt;<b>headLocation</b>()</dt> 
 
<dt>$obj-&gt;<b>partLocation</b>()</dt> 

</dl> <h3>IMAP Commands</h3>
<dl> 
<dt>$obj-&gt;<b>fetchBody</b>($extended)</dt> 
<dd>Returns one string, representing the message's structure as defined by the IMAP protocol. The boolean argument indicates whether you like to have the $extended information, as the imap command 'FETCH BODYSTRUCTURE' defines or the limited information of 'FETCH BODY'.</dd> 
<dt>$obj-&gt;<b>fetchEnvelope</b>()</dt> 
<dd>Returns a string representation of some header information.</dd> 
<dt>$obj-&gt;<b>fetchSize</b>()</dt> 
<dd>Returns the size of the message body.</dd> 
<dt>$obj-&gt;<b>part</b>( [$partnr] )</dt> 
<dd>The partnummer is a list of dot-separated positive integers, numbering (nested) parts in multi-part message bodies. By default, the info of the main message is returned. <p>» example:</p>  <pre>  my $partinfo = $msg-&gt;info-&gt;part('1.2.1');
  print $msg-&gt;info-&gt;part('3.3')-&gt;fetchBody;
    </pre> </dd> 
<dt>$obj-&gt;<b>printStructure</b>( [&lt;$fh|undef&gt;, [$number]] )</dt> 
<dd>Print the structure of the fetch data to the specified $fh or the selected filehandle. When explicitly &quot;undef&quot; is specified as handle, then the output will be returned as string. Only a limited set of the information is displayed. <p>» example:</p>  <pre>  my $imap = ...;
  $imap-&gt;printStructure(\*OUTPUT);
  $imap-&gt;printStructure;
  my $struct = $imap-&gt;printStructure(undef);
    </pre> </dd>
</dl> <h3>Internals</h3> <h2>DETAILS</h2>
<p>See</p>
<dl> 
<dt>RFC2060: &quot;Internet Message Access Protocol IMAP4v1&quot; section 7.4.2</dt> 
 
<dt>RFC2045: &quot;MIME Part One: Format of Internet Message Bodies&quot;.</dt> 

</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Box-IMAP4 version 4.01, built on December 13, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
