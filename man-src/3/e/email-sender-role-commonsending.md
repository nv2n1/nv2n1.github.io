---
title: "Email::Sender::Role::CommonSending(3)"
name: "email-sender-role-commonsending"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-sender-role-commonsending/"
description: "Email::Sender::Role::CommonSending – the common sending tasks most Email::Sender classes will need"
---

<p>Email::Sender::Role::CommonSending – the common sending tasks most Email::Sender classes will need</p> <h2>VERSION</h2>
<p>version 2.601</p> <h2>DESCRIPTION</h2>
<p>Email::Sender::Role::CommonSending provides a number of features that should ease writing new classes that perform the Email::Sender role. Instead of writing a &quot;send&quot; method, implementors will need to write a smaller &quot;send_email&quot; method, which will be passed an Email::Abstract object and envelope containing &quot;from&quot; and &quot;to&quot; entries. The &quot;to&quot; entry will be guaranteed to be an array reference.</p>
<p>A &quot;success&quot; method will also be provided as a shortcut for calling:</p>

<pre>  Email::Sender::Success-&gt;new(...);
</pre>
<p>A few other minor details are handled by CommonSending; for more information, consult the source.</p>
<p>The methods documented here may be overridden to alter the behavior of the CommonSending role.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>prepare_email</h3>
<p>This method is passed a scalar and is expected to return an Email::Abstract object. You probably shouldn't override it in most cases.</p> <h3>prepare_envelope</h3>
<p>This method is passed a hashref and returns a new hashref that should be used as the envelope passed to the &quot;send_email&quot; method. This method is responsible for ensuring that the <i>to</i> entry is an array.</p> <h3>success</h3>
<pre>  ...
  return $self-&gt;success;
</pre>
<p>This method returns a new Email::Sender::Success object. Arguments passed to this method are passed along to the Success's constructor. This is provided as a convenience for returning success from subclasses' &quot;send_email&quot; methods.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
