---
title: "Log::Dispatch::Email(3)"
name: "log-dispatch-email"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-dispatch-email/"
description: "Log::Dispatch::Email – Base class for objects that send log messages via email"
---

<p>Log::Dispatch::Email – Base class for objects that send log messages via email</p> <h2>VERSION</h2>
<p>version 2.71</p> <h2>SYNOPSIS</h2>
<pre><code>  package Log::Dispatch::Email::MySender;
  use Log::Dispatch::Email;
  use base qw( Log::Dispatch::Email );
  sub send_email {
      my $self = shift;
      my %p    = @_;
      # Send email somehow. Message is in $p{message}
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module should be used as a base class to implement Log::Dispatch::* objects that send their log messages via email. Implementing a subclass simply requires the code shown in the &quot;SYNOPSIS&quot; with a real implementation of the &quot;send_email()&quot; method.</p> <h2>CONSTRUCTOR</h2>
<p>The constructor takes the following parameters in addition to the standard parameters documented in Log::Dispatch::Output:</p>
<ul> <li>subject ($) <p>The subject of the email messages which are sent. Defaults to &quot;$0: log email&quot;</p> </li> <li>to ($ or \@) <p>Either a string or a list reference of strings containing email addresses. Required.</p> </li> <li>from ($) <p>A string containing an email address. This is optional and may not work with all mail sending methods.</p> </li> <li>buffered (0 or 1) <p>This determines whether the object sends one email per message it is given or whether it stores them up and sends them all at once. The default is to buffer messages.</p> </li>
</ul> <h2>METHODS</h2>
<p>This class provides the following methods:</p> <h3>$email-&gt;send_email(%p)</h3>
<p>This is the method that must be subclassed. For now the only parameter in the hash is 'message'.</p> <h3>$email-&gt;flush</h3>
<p>If the object is buffered, then this method will call the &quot;send_email()&quot; method to send the contents of the buffer and then clear the buffer.</p> <h3>$email-&gt;DESTROY</h3>
<p>On destruction, the object will call &quot;flush()&quot; to send any pending email.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Log-Dispatch/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Log-Dispatch can be found at &lt;https://github.com/houseabsolute/Log-Dispatch&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2023 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
