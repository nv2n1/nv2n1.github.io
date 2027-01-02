---
title: "SMS::Send::AU::Test(3)"
name: "sms-send-au-test"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sms-send-au-test/"
description: "SMS::Send::AU::Test – SMS::Send Regional-Class Testing Driver"
---

<p>SMS::Send::AU::Test – SMS::Send Regional-Class Testing Driver</p> <h2>SYNOPSIS</h2>
<pre><code>  # Create a testing sender
  my $send = SMS::Send-&gt;new( 'AU-Test' );
  
  # Clear the message trap
  $send-&gt;clear;
  
  # Send a message
  $send-&gt;send_sms(
        text =&gt; 'Hi there',
        to   =&gt; '+61 (4) 1234 5678',
        );
  
  # Get the message from the trap
  my @messages = $send-&gt;messages;</code></pre><h2>DESCRIPTION</h2>
<p>SMS::Send supports two classes of drivers.</p>
<p>An international class named in the format &quot;SMS::Send::Foo&quot;, which only accept international numbers in &quot;+1 XXX XXXXX&quot; format, and regional-context drivers in the format &quot;SMS::Send::XX::Foo&quot; which will also accept a non-leading-plus number in the format applicable within that region (in the above case, Australia).</p>
<p>SMS::Send::AU::Test is the testing driver for the regional class of drivers. Except for the name, it is otherwise identical to SMS::Send::Test.</p>
<p>Its two roles are firstly to always exist (be installed) and secondly to act as a &quot;trap&quot; for messages. Messages sent via SMS::Send::AU::Test always succeed, and the messages can be recovered for testing after sending.</p>
<p>Note that the trap is done on a per-driver-handle basis, and is not shared between multiple driver handles.</p> <h2>METHODS</h2>
<p>SMS::Send::AU::Test inherits all the methods of the parent SMS::Send::Driver class, and adds the following.</p> <h3>messages</h3>
<p>The &quot;messages&quot; method retrieves as a list all of the messages in the message trap.</p> <h3>clear</h3>
<p>The &quot;clear&quot; method clears the message trap. This should be done before each chunk of test code to ensure you are starting from a known state.</p>
<p>Returns true as a convenience.</p> <h2>SUPPORT</h2>
<p>Bugs should be reported via the CPAN bug tracker at</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=SMS-Send&gt;</p>
<p>For other issues, contact the author.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
