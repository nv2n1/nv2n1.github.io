---
title: "FCGI::Engine::ProcManager(3)"
name: "fcgi-engine-procmanager"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcgi-engine-procmanager/"
description: "FCGI::Engine::ProcManager – module for managing FastCGI applications."
---

<p>FCGI::Engine::ProcManager – module for managing FastCGI applications.</p> <h2>DESCRIPTION</h2>
<p>This module is a refactoring of FCGI::ProcManager, it behaves exactly the same, but the API is a little different. The function-oriented API has been removed in favor of object-oriented API. The &quot;pm_&quot; prefix has been removed from the hook routines and instead they now use the &quot;augment&quot; and &quot;inner&quot; functionality from Moose. More docs will come eventually.</p> <h3>Signal Handling</h3>
<p>FCGI::Engine::ProcManager attempts to do the right thing for proper shutdowns.</p>
<p>When it receives a SIGHUP, it sends a SIGTERM to each of its children, and then resumes its normal operations.</p>
<p>When it receives a SIGTERM, it sends a SIGTERM to each of its children, sets an <b><a href="/docs/linux/man/3-alarm/">alarm</a></b>(3) &quot;die timeout&quot; handler, and waits for each of its children to die. If all children die before this timeout, process manager exits with return status 0. If all children do not die by the time the &quot;die timeout&quot; occurs, the process manager sends a SIGKILL to each of the remaining children, and exists with return status 1.</p>
<p>FCGI::Engine::ProcManager uses <b>POSIX::sigaction()</b> to override the default SA_RESTART policy used for perl's %SIG behavior. Specifically, the process manager never uses SA_RESTART, while the child FastCGI servers turn off SA_RESTART around the accept loop, but re-enstate it otherwise.</p>
<p>The desired (and implemented) effect is to give a request as big a chance as possible to succeed and to delay their exits until after their request, while allowing the FastCGI servers waiting for new requests to die right away.</p> <h2>METHODS</h2>
<p>I will fill this in more eventually, but for now if you really wanna know, read the source.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>FCGI::ProcManager</dt> 
<dd>This module is a fork of the FCGI::ProcManager code, with lots of code cleanup as well as general Moosificaition.</dd>
</dl> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007-2010 by Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
