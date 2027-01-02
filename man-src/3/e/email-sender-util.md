---
title: "Email::Sender::Util(3)"
name: "email-sender-util"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-sender-util/"
description: "Email::Sender::Util – random stuff that makes Email::Sender go"
---

<p>Email::Sender::Util – random stuff that makes Email::Sender go</p> <h2>VERSION</h2>
<p>version 2.601</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>easy_transport</h3>
<pre>  my $transport = Email::Sender::Util-&gt;easy_transport($class =&gt; \%arg);
</pre>
<p>This takes the name of a transport class and a set of args to new. It returns an Email::Sender::Transport object of that class.</p>
<p>$class is rewritten to &quot;Email::Sender::Transport::$class&quot; unless it starts with an equals sign (&quot;=&quot;) or contains a colon. The equals sign, if present, will be removed.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
