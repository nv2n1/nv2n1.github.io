---
title: "Log::Dispatch::FileRotate::Mutex(3)"
name: "log-dispatch-filerotate-mutex"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-dispatch-filerotate-mutex/"
description: "Log::Dispatch::FileRotate::Mutex – Flock Based File Mutex."
---

<p>Log::Dispatch::FileRotate::Mutex – Flock Based File Mutex.</p> <h2>VERSION</h2>
<p>version 1.38</p> <h2>SYNOPSIS</h2>
<pre><code>Internal Use Only!</code></pre><h2>DESCRIPTION</h2>
<p>Internal Use Only!</p> <h2>METHODS</h2> <h3>new($path)</h3>
<p>Create a new mutex for the given file path. Only one mutex per path should be created. The path will not actually be opened or locked until you call lock.</p> <h3><b>lock()</b></h3>
<p>Obtains a lock on the path. If the thread id or pid has changed since the path was opened, the path will be re-opened automatically in this thread or process.</p> <h3><b>unlock()</b></h3>
<p>Releases the lock if the current thread or process is holding it.</p> <h3><b>pid()</b>: string</h3>
<p>Get the current process or thread id</p> <h2>SOURCE</h2>
<p>The development version is on github at &lt;https://https://github.com/mschout/perl-log-dispatch-filerotate&gt; and may be cloned from &lt;git://https://github.com/mschout/perl-log-dispatch-filerotate.git&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/mschout/perl-log-dispatch-filerotate/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Michael Schout &lt;mschout@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2005 by Mark Pfeiffer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
