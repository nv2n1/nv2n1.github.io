---
title: "FCGI::Engine::ProcManager::Constrained(3)"
name: "fcgi-engine-procmanager-constrained"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcgi-engine-procmanager-constrained/"
description: "FCGI::Engine::ProcManager::Constrained – FastCGI applications with memory and number of request limits."
---

<p>FCGI::Engine::ProcManager::Constrained – FastCGI applications with memory and number of request limits.</p> <h2>DESCRIPTION</h2>
<p>A constrained process manager that restarts child workers after a number of requests or if they use too much memory.</p>
<p>Most of the memory usage code is stolen from Apache2::SizeLimit.</p> <h2>ATTRIBUTES</h2> <h3>max_requests</h3>
<p>The number of requests a child process can handle before being terminated.</p>
<p>0 (the default) means let child processes do an infinite number of requests</p> <h3>sizecheck_num_requests</h3>
<p>The number of requests between a check on the process size taking place.</p>
<p>0 (the default) means never attempt to check the process size.</p> <h3>max_process_size</h3>
<p>The maximum size of the process (both shared and unshared memory) in KB.</p>
<p>0 (the default) means unlimited.</p> <h3>max_unshared_size</h3>
<p>The maximum amount of memory in KB this process can have that isn't Copy-On-Write shared with other processes.</p>
<p>0 (the default) means unlimited.</p> <h3>min_share_size</h3>
<p>The minimum amount of memory in KB this process can have Copy-On-Write from it's parent process before it is terminate.</p> <h2>METHODS</h2>
<p>I will fill this in more eventually, but for now if you really wanna know, read the source.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>FCGI::Engine::ProcManager</dt> 
 
<dt>Apache2::SizeLimit.</dt> 

</dl> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>AUTHOR</h2>
<p>Tomas Doran &lt;bobtfish@bobtfish.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Code sections copied from Apache2::SizeLimit are Copyright their respective authors.</p>
<p>Copyright 2007-2010 by Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
