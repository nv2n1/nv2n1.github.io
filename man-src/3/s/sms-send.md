---
title: "SMS::Send(3)"
name: "sms-send"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sms-send/"
description: "SMS::Send – Driver-based API for sending SMS messages"
---

<p>SMS::Send – Driver-based API for sending SMS messages</p> <h2>SYNOPSIS</h2>
<pre><code>  # Create a sender
  my $sender = SMS::Send-&gt;new('SomeDriver',
      _login    =&gt; 'myname',
      _password =&gt; 'mypassword',
  );
  
  # Send a message
  my $sent = $sender-&gt;send_sms(
      text =&gt; 'This is a test message',
      to   =&gt; '+61 (4) 1234 5678',
  );
  
  # Did the send succeed.
  if ( $sent ) {
      print "Message sent ok\n";
  } else {
      print "Failed to send message\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;SMS::Send&quot; is intended to provide a driver-based single API for sending SMS and MMS messages. The intent is to provide a single API against which to write the code to send an SMS message.</p>
<p>At the same time, the intent is to remove the limits of some of the previous attempts at this sort of API, like &quot;must be free internet-based SMS services&quot;.</p>
<p>&quot;SMS::Send&quot; drivers are installed separately, and might use the web, email or physical SMS hardware. It could be a free or paid. The details shouldn't matter.</p>
<p>You should not have to care how it is actually sent, only that it has been sent (although some drivers may not be able to provide certainty).</p> <h2>METHODS</h2> <h3>installed_drivers</h3>
<p>The &quot;installed_drivers&quot; the list of SMS::Send drivers that are installed on the current system.</p> <h3>new</h3>
<pre>  # The most basic sender
  $sender = SMS::Send-&gt;new('Test');
  
  # Indicate regional driver with ::
  $sender = SMS::Send-&gt;new('AU::Test');
  
  # Pass arbitrary params to the driver
  $sender = SMS::Send-&gt;new('MyDriver',
      _login    =&gt; 'adam',
      _password =&gt; 'adam',
  );
</pre>
<p>The &quot;new&quot; constructor creates a new SMS sender.</p>
<p>It takes as its first parameter a driver name. These names map the class names. For example driver &quot;Test&quot; matches the testing driver SMS::Send::Test.</p>
<p>Any additional params should be key/value pairs, split into two types.</p>
<p>Params without a leading underscore are &quot;public&quot; options and relate to standardised features within the SMS::Send API itself. At this time, there are no usable public options.</p>
<p>Params <b>with</b> a leading underscore are &quot;private&quot; driver-specific options and will be passed through to the driver unchanged.</p>
<p>Returns a new SMS::Send object, or dies on error.</p> <h3>send_sms</h3>
<pre>  # Send a message to a particular address
  my $result = $sender-&gt;send_sms(
      text =&gt; 'This is a test message',
      to   =&gt; '+61 4 1234 5678',
  );
</pre>
<p>The &quot;send_sms&quot; method sends a standard text SMS message to a destination phone number.</p>
<p>It takes a set of named parameters to describe the message and its destination, again split into two types.</p>
<p>Params without a leading underscore are &quot;public&quot; options and relate to standardised features within the SMS::Send API itself.</p>
<dl> 
<dt>text</dt> 
<dd>The &quot;text&quot; param is compulsory and should be a plain text string of non-zero length. The maximum length is currently determined by the driver, and exceeding this length will result in an exception being thrown if you breach it. <p>Better functionality for determining the maximum-supported length is expected in the future. You input would be welcome.</p> </dd> 
<dt>to</dt> 
<dd>The &quot;to&quot; param is compulsory, and should be an international phone number as indicated by a leading plus &quot;+&quot; character. Punctuation in any form is allowed, and will be stripped out before it is provided to the driver. <p>If and only if your driver is a regional driver (as indicated by a ::-seperated name such as AU::Test) the &quot;to&quot; number can also be in a regional-specific dialing format, &quot;without&quot; a leading plus &quot;+&quot; character.</p> <p>Providing a regional number to a non-regional driver will throw an exception.</p> </dd>
</dl>
<p>Any parameters <b>with</b> a leading underscore are considered private driver-specific options and will be passed through without alteration.</p>
<p>Any other parameters <b>without</b> a leading underscore will be silently stripped out and not passed through to the driver.</p>
<p>After calling &quot;send_sms&quot; the driver will do whatever is required to send the message, including (potentially, but not always) waiting for a confirmation from the network that the SMS has been sent.</p>
<p>Given that drivers may do the actual mechanics of sending a message by quite a large variety of different methods the &quot;send_sms&quot; method may potentially block for some time. Timeout functionality is expected to be added later.</p>
<p>The &quot;send_sms&quot; returns true if the message was sent, or the driver is fire-and-forget and unable to determine success, or false if the message was not sent.</p> <h2>SUPPORT</h2>
<p>Bugs should be reported via the CPAN bug tracker at</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=SMS-Send&gt;</p>
<p>For other issues, contact the author.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
