---
title: "File::Flock::Subprocess(3)"
name: "file-flock-subprocess"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-flock-subprocess/"
description: "File::Flock::Subprocess – This is a wrapper around File::Flock that starts a subprocess and does the locking in the subprocess with File::Flock."
---

<pre> File::Flock::Subprocess - file locking with flock in a subprocess
</pre> <h2>SYNOPSIS</h2>
<pre><code> use File::Flock::Subprocess;
 lock($filename);
 lock($filename, 'shared');
 lock($filename, undef, 'nonblocking');
 lock($filename, 'shared', 'nonblocking');
 unlock($filename);
 lock_rename($oldfilename, $newfilename)
 my $lock = new File::Flock '/somefile';
 $lock-&gt;unlock();
 $lock-&gt;lock_rename('/new/file');
 forget_locks();</code></pre><h2>DESCRIPTION</h2>
<p>This is a wrapper around File::Flock that starts a subprocess and does the locking in the subprocess with File::Flock. The purpose of this is to handle operating systems (eg: Solaris) that do not retain locks across a call to <b>fork()</b>.</p>
<p>The sub-process for this is created with <b>fork()</b> when File::Flock::Subprocess is compiled. I've tried to minimize the side-effects calling <b>fork()</b> by doing calling it early and by using <b>POSIX::_exit()</b> to quit but it is still worth being aware of. I suggest loading File::Flock::Subprocess early.</p>
<p>Use File::Flock::Forking to automatically detect when this is needed.</p>
<p>Read the docs for File::Flock for details of the API.</p> <h2>ERRATA</h2>
<p>Any errors reported by the locking proxy File::Flock::Subprocess starts will be reported as &quot;Compilation Failed&quot; errors because the proxy is started in a BEGIN{} block.</p> <h2>LICENSE</h2>
<p>Copyright (C) 2013 Google, Inc. This module may be used/copied/etc on the same terms as Perl itself.</p>
