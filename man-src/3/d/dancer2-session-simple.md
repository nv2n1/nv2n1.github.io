---
title: "Dancer2::Session::Simple(3)"
name: "dancer2-session-simple"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-session-simple/"
description: "Dancer2::Session::Simple – in-memory session backend for Dancer2"
---

<p>Dancer2::Session::Simple – in-memory session backend for Dancer2</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>DESCRIPTION</h2>
<p>This module implements a very simple session backend, holding all session data in memory. This means that sessions are volatile, and no longer exist when the process exits. This module is likely to be most useful for testing purposes.</p> <h2>DISCLAIMER</h2>
<p>This session factory should not be used in production and is only for single-process application workers. As the sessions objects are stored in-memory, they cannot be shared among multiple workers.</p> <h2>CONFIGURATION</h2>
<p>The setting <b>session</b> should be set to &quot;Simple&quot; in order to use this session engine in a Dancer2 application.</p> <h2>SEE ALSO</h2>
<p>See Dancer2::Core::Session for details about session usage in route handlers.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
