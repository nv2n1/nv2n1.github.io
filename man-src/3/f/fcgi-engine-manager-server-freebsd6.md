---
title: "FCGI::Engine::Manager::Server::FreeBSD6(3)"
name: "fcgi-engine-manager-server-freebsd6"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcgi-engine-manager-server-freebsd6/"
description: "FCGI::Engine::Manager::Server::FreeBSD6 – A subclass of FCGI::Engine::Manager::Server specific to FreeBSD 6.*"
---

<p>FCGI::Engine::Manager::Server::FreeBSD6 – A subclass of FCGI::Engine::Manager::Server specific to FreeBSD 6.*</p> <h2>DESCRIPTION</h2>
<p>This may not even be needed anymore, but at one time it was. This works around the fact that FCGI::ProcManager didn't like to be dameonized on FreeBSD 6.*. I suspect that now that I have switched this to use FCGI::Engine::ProcManager that it is no longer an issue. But at this point I have not have the opportunity to test this theory, so I am leaving this here for historical purposes and as an example of subclassing FCGI::Engine::Manager::Server.</p> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007-2010 by Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
