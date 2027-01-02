---
title: "Test::Email(3)"
name: "test-email"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-email/"
description: "Test::Email – Test Email Contents"
---

<p>Test::Email – Test Email Contents</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::Email;
  # is-a MIME::Entity
  my $email = Test::Email-&gt;new(\@lines);
  # all-in-one test
  $email-&gt;ok({
    # optional search parameters
    from       =&gt; ($is or qr/$regex/),
    subject    =&gt; ($is or qr/$regex/),
    body       =&gt; ($is or qr/$regex/),
    headername =&gt; ($is or qr/$regex/),
  }, "passed tests");
  # single-test header methods
  $email-&gt;header_is($header_name, $value, "$header_name matches");
  $email-&gt;header_ok($header_name, $value, "$header_name matches");
  $email-&gt;header_like($header_name, qr/regex/, "$header_name matches");
  # single-test body methods
  $email-&gt;body_is($header_name, $value, "$header_name matches");
  $email-&gt;body_ok($header_name, $value, "$header_name matches");
  $email-&gt;body_like($header_name, qr/regex/, "$header_name matches");
  # how many MIME parts does the messages contain?
  $email-&gt;parts_ok($parts_count, "there were $parts_count parts found");
  # what is the MIME type of the firs part
  my @parts = $email-&gt;parts(); # see MIME::Entity
  $parts[0]-&gt;mime_type_ok('test/html', 'the first part is type text/html');</code></pre><h2>DESCRIPTION</h2>
<p>Please note that this is ALPHA CODE. As such, the interface is likely to change.</p>
<p>Test::Email is a subclass of MIME::Entity, with the above methods. If you want the messages fetched from a POP3 account, use Test::POP3.</p>
<p>Tests for equality remove trailing newlines from strings before testing. This is because some mail messages have newlines appended to them during the mailing process, which could cause unnecessary confusion.</p>
<p>This module should be 100% self-explanatory. If not, then please look at Test::Simple and Test::More for clarification.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;my $email = Test::Email-&gt;new($lines_aref);&quot;</dt> 
<dd>This is identical to &quot;MIME::Entity-&gt;new()&quot;. See there for details.</dd> 
<dt>&quot;$email-&gt;ok($test_href, $description);&quot;</dt> 
<dd>Using this method, you can test multiple qualities of an email message with one test. This will execute the tests as expected and will produce output just like &quot;Test::Simple::ok&quot; and &quot;Test::More::ok&quot;. Keys for $test_href are either &quot;body&quot;, or they are considered to be the name of a header, case-insensitive.</dd> 
<dt>single-test methods</dt> 
<dd>The single-test methods in the synopsis above are very similar to their counterparts in Test::Simple and Test::More. Please consult those modules for documentation. <p>Please note that tests for equality remove newlines from their operands before testing. This is because some email messages have newlines appended to them during mailing.</p> </dd> 
<dt>&quot;my $ok = $email-&quot;parts_ok($parts_count, $description);&gt;</dt> 
<dd>Check to see how many MIME parts this email contains. Each part is also a Test::Email object.</dd> 
<dt>&quot;my $ok = $email-&quot;mime_type_ok($expected_mime_type, $description);&gt;</dt> 
<dd>Check the MIME type of an email or an email part.</dd>
</dl> <h2>EXPORT</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>Test::Builder, Test::Simple, Test::More, Test::POP3</p> <h2>TODO</h2>
<p>I am open to suggestions.</p> <h2>AUTHOR</h2>
<p>James Tolley, &lt;james@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2007-2008 by James Tolley</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
