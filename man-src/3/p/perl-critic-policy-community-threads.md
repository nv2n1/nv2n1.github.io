---
title: "Perl::Critic::Policy::Community::Threads(3)"
name: "perl-critic-policy-community-threads"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-community-threads/"
description: "Perl::Critic::Policy::Community::Threads – Interpreter-based threads are officially discouraged"
---

<p>Perl::Critic::Policy::Community::Threads – Interpreter-based threads are officially discouraged</p> <h2>DESCRIPTION</h2>
<p>Perl interpreter threads are officially discouraged. They were created to emulate fork() in Windows environments, and are not fast or lightweight as one may expect. Non-blocking code or I/O can be easily parallelized by using an event loop such as POE, IO::Async, or Mojo::IOLoop. Blocking code is usually better parallelized by forking, which on Unix-like systems is fast and efficient. Modules such as forks and Parallel::Prefork can make forking easier to work with, as well as forking modules for event loops such as POE::Wheel::Run, IO::Async::Process, or &quot;subprocess&quot; in Mojo::IOLoop.</p> <h2>AFFILIATION</h2>
<p>This policy is part of Perl::Critic::Community.</p> <h2>CONFIGURATION</h2>
<p>This policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Dan Book, &quot;dbook@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, Dan Book.</p>
<p>This library is free software; you may redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic</p>
