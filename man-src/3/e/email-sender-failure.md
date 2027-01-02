---
title: "Email::Sender::Failure(3)"
name: "email-sender-failure"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-sender-failure/"
description: "Email::Sender::Failure – a report of failure from an email sending transport"
---

<p>Email::Sender::Failure – a report of failure from an email sending transport</p> <h2>VERSION</h2>
<p>version 2.601</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>message</h3>
<p>This method returns the failure message, which should describe the failure. Failures stringify to this message.</p> <h3>code</h3>
<p>This returns the numeric code of the failure, if any. This is mostly useful for network protocol transports like SMTP. This may be undefined.</p> <h3>recipients</h3>
<p>This returns a list of addresses to which the email could not be sent.</p> <h2>METHODS</h2> <h3>throw</h3>
<p>This method can be used to instantiate and throw an Email::Sender::Failure object at once.</p>

<pre>  Email::Sender::Failure-&gt;throw(\%arg);
</pre>
<p>Instead of a hashref of args, you can pass a single string argument which will be used as the &quot;message&quot; of the new failure.</p> <h2>SEE ALSO</h2>
<ul> <li>Email::Sender::Permanent</li> <li>Email::Sender::Temporary</li> <li>Email::Sender::Multi</li>
</ul> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
