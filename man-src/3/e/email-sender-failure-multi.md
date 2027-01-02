---
title: "Email::Sender::Failure::Multi(3)"
name: "email-sender-failure-multi"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-sender-failure-multi/"
description: "Email::Sender::Failure::Multi – an aggregate of multiple failures"
---

<p>Email::Sender::Failure::Multi – an aggregate of multiple failures</p> <h2>VERSION</h2>
<p>version 2.601</p> <h2>DESCRIPTION</h2>
<p>A multiple failure report is raised when more than one failure is encountered when sending a single message, or when mixed states were encountered.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>failures</h3>
<p>This method returns a list of other Email::Sender::Failure objects represented by this multi.</p> <h2>METHODS</h2> <h3>isa</h3>
<p>A multiple failure will report that it is a Permanent or Temporary if all of its contained failures are failures of that type.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
