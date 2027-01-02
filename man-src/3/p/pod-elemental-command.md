---
title: "Pod::Elemental::Command(3)"
name: "pod-elemental-command"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-elemental-command/"
description: "Pod::Elemental::Command – a =command paragraph"
---

<p>Pod::Elemental::Command – a =command paragraph</p> <h2>VERSION</h2>
<p>version 0.103006</p> <h2>OVERVIEW</h2>
<p>This is a role to be included by paragraph classes that represent Pod commands. It defines &quot;as_pod_string&quot; and &quot;as_debug_string&quot; methods. Most code looking for commands will check for the inclusion of this role, so be sure to use it even if you override the provided methods. Classes implementing this role must also provide a &quot;command&quot; method. Generally this method will implemented by an attribute, but this is not necessary.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
