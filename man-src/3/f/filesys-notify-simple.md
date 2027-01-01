---
title: "Filesys::Notify::Simple(3)"
name: "filesys-notify-simple"
section: "3"
letter: "f"
url: "/docs/linux/man/3-filesys-notify-simple/"
description: "Filesys::Notify::Simple – Simple and dumb file system watcher"
---

<p>Filesys::Notify::Simple – Simple and dumb file system watcher</p> <h2>SYNOPSIS</h2>
<pre><code>  use Filesys::Notify::Simple;
  my $watcher = Filesys::Notify::Simple-&gt;new([ "." ]);
  $watcher-&gt;wait(sub {
      for my $event (@_) {
          $event-&gt;{path} # full path of the file updated
      }
  });</code></pre><h2>DESCRIPTION</h2>
<p>Filesys::Notify::Simple is a simple but unified interface to get notifications of changes to a given filesystem path. It utilizes inotify2 on Linux, fsevents on OS X, kqueue on FreeBSD and FindFirstChangeNotification on Windows if they're installed, with a fallback to the full directory scan if they're not available.</p>
<p>There are some limitations in this module. If you don't like it, use File::ChangeNotify.</p>
<ul> <li>There is no file name based filter. Do it in your own code.</li> <li>You can not get types of events (created, updated, deleted).</li> <li>Currently &quot;wait&quot; method blocks.</li>
</ul>
<p>In return, this module doesn't depend on any non-core modules. Platform specific optimizations with Linux::Inotify2, Mac::FSEvents, Filesys::Notify::KQueue and Win32::ChangeNotify are truely optional.</p>
<p>NOTE: Using Win32::ChangeNotify may put additional limitations.</p>
<ul> <li>Win32::ChangeNotify uses FindFirstChangeNotificationA so that Unicode characters can not be handled. On cygwin (1.7 or later), Unicode characters should be able to be handled when Win32::ChangeNotify is not used.</li> <li>If more than 64 directories are included under the specified paths, an error occurrs.</li>
</ul> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>File::ChangeNotify Mac::FSEvents Linux::Inotify2 Filesys::Notify::KQueue Win32::ChangeNotify</p>
