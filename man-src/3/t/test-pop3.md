---
title: "Test::POP3(3)"
name: "test-pop3"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-pop3/"
description: "Test::POP3 – Automate Email Delivery Tests"
---

<p>Test::POP3 – Automate Email Delivery Tests</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::POP3;
  my $pop = Test::POP3-&gt;new({
      host =&gt; $host,
      user =&gt; $user,
      pass =&gt; $pass,
  });
  
  # this will delete all messages from the server
  ok($count == $pop-&gt;wait_for_email_count($count,$timeout),"got $count");
  # find and delete a single email message which matches these rules
  # see Test::Email for more information
  $pop-&gt;ok({
    # optional search parameters
    to         =&gt; ($is or qr/is like/),
    from       =&gt; ($is or qr/is like/),
    subject    =&gt; ($is or qr/is like/),
    body       =&gt; ($is or qr/is like/),
    headername =&gt; ($is or qr/is like/),
  }, "got message");
  ok($pop-&gt;get_email_count() == $count, "$count emails in cache");
  # get the Test::Email object
  my @email = $pop-&gt;get_email();
  ok($pop-&gt;delete_all() == 2, "deleted 2 messages");
  # tweak MIME::Parser settings
  my $parser = $pop-&gt;get_parser();</code></pre><h2>DESCRIPTION</h2>
<p>Please note that this is ALPHA CODE. As such, the interface is likely to change.</p>
<p>This module can help you to create automated tests of email delivered to a POP3 account.</p>
<p>Messages retrieved from the server but not yet matched by a test will be cached until either that message is the first to pass a test, or is returned by &quot;$pop3-&gt;get_email()&quot;. Messages returned are Test::Email objects.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;my $pop = Test::POP3-&gt;new($href);&quot;</dt> 
<dd>The arguments passed in the href are host, user, and pass.</dd> 
<dt>&quot;my $count = $pop-&gt;wait_for_email_count($count, $timeout_seconds?);&quot;</dt> 
<dd><b>Calling this method will result in all messages being deleted from the server.</b> This will wait up to $timeout seconds for there to be $count unprocessed messages found on the server. After $count or more messages are found, or after $timeout seconds, the current email count will be returned. $timeout_seconds defaults to 30.</dd> 
<dt>&quot;my @email = $pop-&gt;get_email();&quot;</dt> 
<dd>Get all of the email messages currently in local cache. You should call &quot;$pop3-&gt;wait_for_email_count($count)&quot; before calling this method if you think that there may be messages on the server yet to be retrieved. Calling this method will cause the local cache to be emptied. Email messages returned will be Test::Email objects.</dd> 
<dt>&quot;my $count = $pop-&gt;get_email_count($check_server);&quot;</dt> 
<dd>This will return the number of email messages in the cache. If $check_server is true, then the server will be checked once before the count is determined. If you would like to wait for messages to arrive on the server, and then be downloaded prior to counting, use &quot;$pop3-&gt;wait_for_email_count()&quot;.</dd> 
<dt>&quot;my $ok = $pop-&gt;ok($test_href, $description);&quot;</dt> 
<dd>Calling this method will cause the email in the local cache to be tested, according to the contents of $test_href. The first email which passes all tests will be deleted from the local cache. Since this method only checks the local cache, you will want to call &quot;$pop3-&gt;wait_for_email_count()&quot; before calling this method. &quot;ok&quot; will produce TAP output, identical to &quot;Test::Simple::ok&quot; and &quot;Test::More::ok&quot;.</dd> 
<dt>&quot;my $parser = $pop-&gt;get_parser();&quot;</dt> 
<dd>Test::POP3 uses MIME::Parser to process the messages. (MIME is not yet handled by &quot;Test::Email&quot;, it will be soon.) Use this method if you want to manage the parser.</dd>
</dl> <h2>EXPORT</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>Test::Builder, Test::Simple, Test::More, MIME::Parser</p> <h2>AUTHOR</h2>
<p>James Tolley, &lt;james@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2007 by James Tolley</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
