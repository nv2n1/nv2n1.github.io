---
title: "Email::MIME::Kit::Role::KitReader(3)"
name: "email-mime-kit-role-kitreader"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-mime-kit-role-kitreader/"
description: "Email::MIME::Kit::Role::KitReader – things that can read kit contents"
---

<p>Email::MIME::Kit::Role::KitReader – things that can read kit contents</p> <h2>VERSION</h2>
<p>version 3.000008</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>IMPLEMENTING</h2>
<p>This role also performs Email::MIME::Kit::Role::Component.</p>
<p>Classes implementing this role must provide a &quot;get_kit_entry&quot; method. It will be called with one parameter, the name of a path to an entry in the kit. It should return a reference to a scalar holding the contents (as octets) of the named entry. If no entry is found, it should raise an exception.</p>
<p>A method called &quot;get_decoded_kit_entry&quot; is provided. It behaves like &quot;get_kit_entry&quot;, but assumes that the entry for that name is stored in UTF-8 and will decode it to text before returning.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
