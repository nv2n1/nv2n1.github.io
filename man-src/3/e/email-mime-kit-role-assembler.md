---
title: "Email::MIME::Kit::Role::Assembler(3)"
name: "email-mime-kit-role-assembler"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-mime-kit-role-assembler/"
description: "Email::MIME::Kit::Role::Assembler – things that assemble messages (or parts)"
---

<p>Email::MIME::Kit::Role::Assembler – things that assemble messages (or parts)</p> <h2>VERSION</h2>
<p>version 3.000008</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>IMPLEMENTING</h2>
<p>This role also performs Email::MIME::Kit::Role::Component.</p>
<p>Classes implementing this role must provide an &quot;assemble&quot; method. This method will be passed a hashref of assembly parameters, and should return the fully assembled Email::MIME object.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
