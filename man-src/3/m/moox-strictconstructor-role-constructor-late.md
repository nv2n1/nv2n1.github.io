---
title: "MooX::StrictConstructor::Role::Constructor::Late(3)"
name: "moox-strictconstructor-role-constructor-late"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-strictconstructor-role-constructor-late/"
description: "MooX::StrictConstructor::Role::Constructor::Late – a role to make Moo constructors strict at the end of construction"
---

<p>MooX::StrictConstructor::Role::Constructor::Late – a role to make Moo constructors strict at the end of construction</p> <h2>DESCRIPTION</h2>
<p>This role wraps Method::Generate::Constructor with a bit of code that ensures that all arguments passed to the constructor are valid init_args for the class. The check is done at the end of construction, allowing &quot;BUILD&quot; methods to delete parameters to exempt them from the strict checks.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooX-StrictConstructor&gt; or by email to bug-MooX-StrictConstructor@rt.cpan.org &lt;mailto:bug-MooX-StrictConstructor@rt.cpan.org&gt;.</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>George Hartzell &lt;hartzell@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by George Hartzell.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
