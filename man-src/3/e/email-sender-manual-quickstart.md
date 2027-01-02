---
title: "Email::Sender::Manual::QuickStart(3)"
name: "email-sender-manual-quickstart"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-sender-manual-quickstart/"
description: "Email::Sender::Manual::QuickStart – how to start using Email::Sender right now"
---

<p>Email::Sender::Manual::QuickStart – how to start using Email::Sender right now</p> <h2>VERSION</h2>
<p>version 2.601</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>QUICK START</h2> <h3>Let's Send Some Mail!</h3>
<p>No messing around, let's just send some mail.</p>

<pre>  use strict;
  use Email::Sender::Simple qw(sendmail);
  use Email::MIME;
  # You can make an email object in lots of ways.  Pick one you like!
  my $email = Email::MIME-&gt;create(...);
  sendmail($email);
</pre>
<p>That's it. Your message goes out into the internet and tries to get delivered to &quot;x.ample@example.com&quot;.</p>
<p>In the example above, $email could be an Email::MIME object, a MIME::Entity, a string containing an email message, or one of several other types of input. If &quot;Email::Abstract&quot; can understand a value, it can be passed to Email::Sender::Simple. Email::Sender::Simple tries to make a good guess about how to send the message. It will usually try to use the <i>sendmail</i> program on unix-like systems and to use SMTP on Windows. You can specify a transport, if you need to, but normally that shouldn't be an issue. (See &quot;Picking a Transport&quot;, though, for more information.)</p>
<p>Also note that we imported and used a &quot;sendmail&quot; routine in the example above. This is exactly the same as saying:</p>

<pre>  Email::Sender::Simple-&gt;send($email);
</pre>
<p>...but it's a lot easier to type. You can use either one.</p>
<p><i>envelope information</i></p>
<p>We didn't have to tell Email::Sender::Simple where to send the message. If you don't specify recipients, it will use all the email addresses it can find in the <i>To</i> and <i>Cc</i> headers by default. It will use Email::Address::XS to parse those fields. Similarly, if no sender is specified, it will use the first address found in the <i>From</i> header.</p>
<p>In most email transmission systems, though, the headers are not by necessity tied to the addresses used as the sender and recipients. For example, your message header might say &quot;From: mailing-list@example.com&quot; while your SMTP client says &quot;MAIL FROM:&lt;verp-1234@lists.example.com&gt;&quot;. This is a powerful feature, and is necessary for many email application. Being able to set those distinctly is important, and Email::Sender::Simple lets you do this:</p>

<pre>  sendmail($email, { to =&gt; [ $to_1, $to_2 ], from =&gt; $sender });
</pre>
<p><i>in case of error</i></p>
<p>When the message is sent successfully (at least on to its next hop), &quot;sendmail&quot; will return a true value -- specifically, an Email::Sender::Success object. This object only rarely has much use. What's more useful is what happens if the message can't be sent.</p>
<p>If there is an error sending the message, an exception will be thrown. It will be an object belonging to the class Email::Sender::Failure. This object will have a &quot;message&quot; attribute describing the nature of the failure. There are several specialized forms of failure, like Email::Sender::Failure::Multi, which is thrown when more than one error is encountered when trying to send. You don't need to know about these to use Email::Sender::Simple, though. All you need to know is that &quot;sendmail&quot; returns true on success and dies on failure.</p>
<p>If you'd rather not have to catch exceptions for failure to send mail, you can use the &quot;try_to_send&quot; method, which can be imported as &quot;try_to_sendmail&quot;. This method will return just false on failure to send mail.</p>
<p>For example:</p>

<pre>  Email::Sender::Simple-&gt;try_to_send($email, { ... });
  use Email::Sender::Simple qw(try_to_sendmail);
  try_to_sendmail($email, { ... });
</pre>
<p>Some Email::Sender transports can signal success if some, but not all, recipients could be reached. Email::Sender::Simple does its best to ensure that this never happens. When you are using Email::Sender::Simple, mail should either be sent or not. Partial success should never occur.</p> <h3>Picking a Transport</h3>
<p><i>passing in your own transport</i></p>
<p>If Email::Sender::Simple doesn't pick the transport you want, or if you have more specific needs, you can specify a transport in several ways. The simplest is to build a transport object and pass it in. You can read more about transports elsewhere. For now, we'll just assume that you need to send mail via SMTP on an unusual port. You can send mail like this:</p>

<pre>  my $transport = Email::Sender::Transport::SMTP-&gt;new({
    host =&gt; 'smtp.example.com',
    port =&gt; 2525,
  });
  sendmail($email, { transport =&gt; $transport });
</pre>
<p>Now, instead of guessing at what transport to use, Email::Sender::Simple will use the one you provided. This transport will have to be specified for each call to &quot;sendmail&quot;, so you might want to look at other options, which follow.</p>
<p><i>specifying transport in the environment</i></p>
<p>If you have a program that makes several calls to Email::Sender::Simple, and you need to run this program using a different mailserver, you can set environment variables to change the default. For example:</p>

<pre>  $ export EMAIL_SENDER_TRANSPORT=SMTP
  $ export EMAIL_SENDER_TRANSPORT_host=smtp.example.com
  $ export EMAIL_SENDER_TRANSPORT_port=2525
  $ perl your-program
</pre>
<p>It is important to note that if you have set the default transport by using the environment, <i>no subsequent </i><i>&quot;transport&quot;</i><i> args to </i><i>&quot;sendmail&quot;</i><i> will be</i> <i>respected</i>. If you set the default transport via the environment, that's it. Everything will use that transport. (Also, note that while we gave the host and port arguments above in lower case, the casing of arguments in the environment is flattened to support systems where environment variables are of a fixed case. So, &quot;EMAIL_SENDER_TRANSPORT_PORT&quot; would also work.</p>
<p>This is extremely valuable behavior, as it allows you to audit every message that would be sent by a program by running something like this:</p>

<pre>  $ export EMAIL_SENDER_TRANSPORT=Maildir
  $ perl your-program
</pre>
<p>In that example, any message sent via Email::Sender::Simple would be delivered to a maildir in the current directory.</p>
<p><i>subclassing to change the default transport</i></p>
<p>If you want to use a library that will behave like Email::Sender::Simple but with a different default transport, you can subclass Email::Sender::Simple and replace the &quot;build_default_transport&quot; method.</p> <h3>Testing</h3>
<p>Email::Sender::Simple makes it very, very easy to test code that sends email. The simplest way is to do something like this:</p>

<pre>  use Test::More;
  BEGIN { $ENV{EMAIL_SENDER_TRANSPORT} = 'Test' }
  use YourCode;
  YourCode-&gt;run;
  my @deliveries = Email::Sender::Simple-&gt;default_transport-&gt;deliveries;
</pre>
<p>Now you've got an array containing every delivery performed through Email::Sender::Simple, in order. Because you set the transport via the environment, no other code will be able to force a different transport.</p>
<p>When testing code that forks, Email::Sender::Transport::SQLite can be used to allow every child process to deliver to a single, easy to inspect destination database.</p> <h3>Hey, where's my Bcc support?</h3>
<p>A common question is &quot;Why doesn't Email::Sender::Simple automatically respect my Bcc header?&quot; This is often combined with, &quot;Here is a patch to 'fix' it.&quot; This is not a bug or oversight. Bcc is being ignored intentionally for now because simply adding the Bcc addresses to the message recipients would not produce the usually-desired behavior.</p>
<p>For example, here is a set of headers:</p>

<pre>  From: sender@example.com
  To:   to_rcpt@example.com
  Cc:   cc_rcpt@example.com
  Bcc:  the_boss@example.com
</pre>
<p>In this case, we'd expect the message to be delivered to three people: to_rcpt, cc_rcpt, and the_boss. This is why it's often suggested that the Bcc header should be a source for envelope recipients. In fact, though, a message with a Bcc header should probably be delivered <i>only</i> to the Bcc recipients. The &quot;B&quot; in Bcc means &quot;blind.&quot; The other recipients should not see who has been Bcc'd. This means you want to send <i>two</i> messages: one to to_rcpt and cc_rcpt, with no Bcc header present; and another to the_boss only, with the Bcc header. <b>If you just pick up Bcc addresses as</b> <b>recipients, everyone will see who was Bcc'd.</b></p>
<p>Email::Sender::Simple promises to send messages atomically. That is: it won't deliver to only some of the recipients, and not to others. That means it can't automatically detect the Bcc header and make two deliveries. There would be a possibility for the second to fail after the first succeeded, which would break the promise of a pure failure or success.</p>
<p>The other strategy for dealing with Bcc is to remove the Bcc header from the message and then inject the message with an envelope including the Bcc addresses. The envelope information will not be visible to the final recipients, so this is safe. Unfortunately, this requires modifying the message, and Email::Sender::Simple should not be altering the mutable email object passed to it. There is no &quot;clone&quot; method on Email::Abstract, so it cannot just build a clone and modify that, either. When such a method exists, Bcc handling may be possible.</p>
<p><i>Example Bcc Handling</i></p>
<p>If you want to support the Bcc header now, it is up to you to deal with how you want to munge the mail and inject the (possibly) munged copies into your outbound mailflow. It is not reasonable to suggest that Email::Sender::Simple do this job.</p>
<p>Example 1: Explicitly set the envelope recipients for Bcc recipients</p>
<p>Create the email without a Bcc header, send it to the Bcc users explicitly and then send it to the To/Cc users implicitly.</p>

<pre>  my $message = create_email_mime_msg;  # &lt;- whatever you do to get the message
  $message-&gt;header_set('bcc');          # delete the Bcc header before sending
  sendmail($message, { to =&gt; $rcpt });  # send to explicit Bcc address
  sendmail($message);                   # and then send as normal
</pre>
<p>Example 2: Explicitly set the envelope recipients for all recipients</p>
<p>You can make a single call to &quot;sendmail&quot; by pulling all the recipient addresses from the headers yourself and specifying all the envelope recipients once. Again, delete the Bcc header before the message is sent.</p> <h2>SEE ALSO</h2> <h3>This is awesome! Where can I learn more?</h3>
<p>Have a look at Email::Sender::Manual, where all the manual's documents are listed. You can also look at the documentation for Email::Sender::Simple and the various Email::Sender::Transport classes.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
