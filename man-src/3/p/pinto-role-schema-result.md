---
title: "Pinto::Role::Schema::Result(3)"
name: "pinto-role-schema-result"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pinto-role-schema-result/"
description: "Pinto::Role::Schema::Result – Attributes and methods for all Schema::Result objects"
---

<p>Pinto::Role::Schema::Result – Attributes and methods for all Schema::Result objects</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>DESCRIPTION</h2>
<p>This role adds a Pinto::Repository attributes. It should only be applied to Pinto::Schema::Result subclasses, as it will reach into the underlying Pinto::Schema object to get at the repo.</p>
<p>This gives us a back door for injecting additional attributes into Pinto::Schema::Result objects, since those are usually created by DBIx::Class and we don't have control over the construction process.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
