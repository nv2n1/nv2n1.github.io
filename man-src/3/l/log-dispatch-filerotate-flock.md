---
title: "Log::Dispatch::FileRotate::Flock(3)"
name: "log-dispatch-filerotate-flock"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-dispatch-filerotate-flock/"
description: "Log::Dispatch::FileRotate::Flock – File Locking Functions for Log::Dispatch::FileRotate"
---

<p>Log::Dispatch::FileRotate::Flock – File Locking Functions for Log::Dispatch::FileRotate</p> <h2>VERSION</h2>
<p>version 1.38</p> <h2>SYNOPSIS</h2>
<pre><code> Internal Use Only!</code></pre><h3>DESCRIPTION</h3><p>Internal Use Only!</p><h2>METHODS</h2> <h3>safe_flock($filehandle, $flags): boolean</h3>
<p>This is a wrapper around flock() that handles things such as interruption of the call by a signal automatically.</p> <h3>flopen($path): ($filehandle, $inode)</h3>
<p>This function is similar to BSD's flopen() function. It opens a file, obtiains an exclusive lock on it using flock(), and handles a bunch of race conditions that can happen. It returns the opened filehandle and the inode of the file on success, nothing on failure.</p> <h2>SOURCE</h2>
<p>The development version is on github at &lt;https://https://github.com/mschout/perl-log-dispatch-filerotate&gt; and may be cloned from &lt;git://https://github.com/mschout/perl-log-dispatch-filerotate.git&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/mschout/perl-log-dispatch-filerotate/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Michael Schout &lt;mschout@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2005 by Mark Pfeiffer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
