---
title: "File::Flock(3)"
name: "file-flock"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-flock/"
description: "File::Flock – Lock files using the flock() call."
---

<pre> File::Flock - file locking with flock
</pre> <h2>SYNOPSIS</h2>
<pre><code> use File::Flock;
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
<p>Lock files using the <b>flock()</b> call. If the file to be locked does not exist, then the file is created. If the file was created then it will be removed when it is unlocked assuming it's still an empty file.</p>
<p>Locks can be created by new'ing a <b>File::Flock</b> object. Such locks are automatically removed when the object goes out of scope. The <b>unlock()</b> method may also be used.</p>
<p><b>lock_rename()</b> is used to tell File::Flock when a file has been renamed (and thus the internal locking data that is stored based on the filename should be moved to a new name). <b>unlock()</b> the new name rather than the original name.</p>
<p>Locks are released on process exit when the process that created the lock exits. Subprocesses that exit do not remove locks. Use <b>forget_locks()</b> or <b>POSIX::_exit()</b> to prevent unlocking on process exit.</p> <h2>SEE ALSO</h2>
<p>See File::Flock::Subprocess for a variant that uses a subprocess to hold the locks so that the locks survive when the parent process forks. See File::Flock::Forking for a way to automatically choose between File::Flock and File::Flock::Subprocess.</p> <h2>LICENSE</h2>
<p>Copyright (C) 1996-2012 David Muir Sharnoff &lt;cpan@dave.sharnoff.org&gt; Copyright (C) 2013 Google, Inc. This module may be used/copied/etc on the same terms as Perl itself.</p> <h2>PACKAGERS</h2>
<p>File::Flock is packaged for Fedora by Emmanuel Seyman &lt;emmanuel.seyman@club-internet.fr&gt;.</p>
