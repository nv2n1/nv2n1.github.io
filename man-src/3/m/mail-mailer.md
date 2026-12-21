---
title: "Mail::Mailer(3)"
name: "mail-mailer"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mailer/"
description: "Mail::Mailer – send simple emails"
---

<p>Mail::Mailer – send simple emails</p> <h2>INHERITANCE</h2>
<pre> Mail::Mailer
   is an IO::Handle
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::Mailer;
  use Mail::Mailer qw(mail);    # specifies default mailer
  $mailer = Mail::Mailer-&gt;new;
  $mailer = Mail::Mailer-&gt;new($type, @args);
  $mailer-&gt;open(\%headers);
  print $mailer $body;
  $mailer-&gt;close
      or die "couldn't send whole message: $!\n";</code></pre><h2>DESCRIPTION</h2>
<p>Sends mail using any of the built-in methods. As TYPE argument to <b>new()</b>, you can specify any of</p>
<dl> 
<dt>&quot;sendmail&quot;</dt> 
<dd>Use the &quot;sendmail&quot; program to deliver the mail.</dd> 
<dt>&quot;smtp&quot;</dt> 
<dd>Use the &quot;smtp&quot; protocol via Net::SMTP to deliver the mail. The server to use can be specified in @args with  <pre> $mailer = Mail::Mailer-&gt;new('smtp', Server =&gt; $server);
    </pre> <p>The smtp mailer does not handle &quot;Cc&quot; and &quot;Bcc&quot; lines, neither their &quot;Resent-*&quot; fellows. The &quot;Debug&quot; options enables debugging output from &quot;Net::SMTP&quot;.</p> <p>[added 2.21] You may also use the &quot;StartTLS =&gt; 1&quot; options to upgrade the connection with STARTTLS. The same for option &quot;SSL =&gt; 1&quot;.</p> <p>You may also use the &quot;Auth =&gt; [ $user, $password ]&quot; option for SASL authentication. To make this work, you have to install the Authen::SASL distribution yourself: it is not automatically installed.</p> </dd> 
<dt>&quot;smtps&quot;</dt> 
<dd>This option is <b>deprecated</b> when you have &quot;libnet&quot; 1.28 (2014) and above. <p>Use the smtp over ssl protocol via Net::SMTP::SSL to deliver the mail. Usage is identical to &quot;smtp&quot;. You have to install Authen::SASL as well.</p>  <pre> $mailer = Mail::Mailer-&gt;new('smtps', Server =&gt; $server);
    </pre> </dd> 
<dt>&quot;qmail&quot;</dt> 
<dd>Use qmail's qmail-inject program to deliver the mail.</dd> 
<dt>&quot;testfile&quot;</dt> 
<dd>Used for debugging, this displays the data to the file named in $Mail::Mailer::testfile::config{outfile} which defaults to a file named &quot;mailer.testfile&quot;. No mail is ever sent.</dd>
</dl>
<p>&quot;Mail::Mailer&quot; will search for executables in the above order. The default mailer will be the first one found.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>Mail::Mailer-&gt;<b>new</b>($type, %options)</dt> 
<dd>The $type is one of the back-end sender implementations, as described in the DESCRIPTION chapter of this manual page. The %options are passed to that back-end.</dd> 
<dt>$obj-&gt;<b>open</b>(HASH)</dt> 
<dd>The HASH consists of key and value pairs, the key being the name of the header field (eg, &quot;To&quot;), and the value being the corresponding contents of the header field. The value can either be a scalar (eg, &quot;gnat@frii.com&quot;) or a reference to an array of scalars (&quot;eg, ['gnat@frii.com', 'Tim.Bunce@ig.co.uk']&quot;).</dd>
</dl> <h2>DETAILS</h2> <h3>ENVIRONMENT VARIABLES</h3>
<dl> 
<dt>PERL_MAILERS</dt> 
<dd>Augments/override the build in choice for binary used to send out our mail messages. <p>Format:</p>  <pre>    &quot;type1:mailbinary1;mailbinary2;...:type2:mailbinaryX;...:...&quot;
    </pre> <p>Example: assume you want you use private sendmail binary instead of mailx, one could set &quot;PERL_MAILERS&quot; to:</p>  <pre>    &quot;mail:/does/not/exists:sendmail:$HOME/test/bin/sendmail&quot;
    </pre> <p>On systems which may include &quot;:&quot; in file names, use &quot;|&quot; as separator between type-groups.</p>  <pre>    &quot;mail:c:/does/not/exists|sendmail:$HOME/test/bin/sendmail&quot;
    </pre> </dd>
</dl> <h3>BUGS</h3>
<p>Mail::Mailer does not help with folding, and does not protect against various web-script hacker attacks, for instance where a new-line is inserted in the content of the field.</p> <h2>SEE ALSO</h2>
<p>This module is part of the MailTools distribution, <i>http://perl.overmeer.net/mailtools/</i>.</p> <h2>AUTHORS</h2>
<p>The MailTools bundle was developed by Graham Barr. Later, Mark Overmeer took over maintenance without commitment to further development.</p>
<p>Mail::Cap by Gisle Aas &lt;aas@oslonett.no&gt;. Mail::Field::AddrList by Peter Orbaek &lt;poe@cit.dk&gt;. Mail::Mailer and Mail::Send by Tim Bunce &lt;Tim.Bunce@ig.co.uk&gt;. For other contributors see ChangeLog.</p> <h2>LICENSE</h2>
<p>Copyrights 1995-2000 Graham Barr &lt;gbarr@pobox.com&gt; and 2001-2024 Mark Overmeer &lt;perl@overmeer.net&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://www.perl.com/perl/misc/Artistic.html</i></p>
