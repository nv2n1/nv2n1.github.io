---
title: "FCGI::Engine::Core(3)"
name: "fcgi-engine-core"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcgi-engine-core/"
description: "FCGI::Engine::Core – A base class for various FCGI::Engine flavors"
---

<p>FCGI::Engine::Core – A base class for various FCGI::Engine flavors</p> <h2>DESCRIPTION</h2>
<p>This is a base class for various FCGI::Engine flavors, it should be possible to subclass this to add different approaches to FCGI::Engine.</p>
<p>The basic FCGI::Engine shows a Catalyst/CGI::Application style approach with a simple handler class, while the FCGI::Engine::PSGI shows how this can be used to run things like PSGI applications.</p>
<p>This class is mostly of interest to other FCGI::Engine flavor developers, who should pretty much just read the source. The relevant docs are to be found in FCGI::Engine and FCGI::Engine::PSGI.</p> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007-2010 by Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
