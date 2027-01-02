---
title: "Pinto::Locker(3)"
name: "pinto-locker"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pinto-locker/"
description: "Pinto::Locker – Manage locks to synchronize concurrent operations"
---

<p>Pinto::Locker – Manage locks to synchronize concurrent operations</p> <h2>VERSION</h2>
<p>version 0.14</p>  <h2>METHODS</h2> <h3>lock</h3>
<p>Attempts to get a lock on a Pinto repository. If the repository is already locked, we will attempt to contact the current lock holder and make sure they are really alive. If not, then we will steal the lock. If they are, then we patiently wait until we timeout, which is about 60 seconds.</p> <h3>unlock</h3>
<p>Releases the lock on the Pinto repository so that other processes can get to work.</p>
<p>In many situations, a Pinto repository is a shared resource. At any given moment, multiple processes may be trying to add distributions, remove packages, or pull files from a mirror. To keep things working properly, we can only let one process fiddle with the repository at a time. This module manages a lock file for that purpose.</p>
<p>Supposedly, this does work on NFS. But it cannot steal the lock from a dead process if that process was not running on the same host.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
