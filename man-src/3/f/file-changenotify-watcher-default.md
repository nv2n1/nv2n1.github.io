---
title: "File::ChangeNotify::Watcher::Default(3)"
name: "file-changenotify-watcher-default"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-changenotify-watcher-default/"
description: "File::ChangeNotify::Watcher::Default – Fallback default watcher subclass"
---

<p>File::ChangeNotify::Watcher::Default – Fallback default watcher subclass</p> <h2>VERSION</h2>
<p>version 0.31</p> <h2>DESCRIPTION</h2>
<p>This class implements watching by comparing two snapshots of the filesystem tree. It if inefficient and dumb, and so it is the subclass of last resort.</p>
<p>Its &quot;$watcher-&gt;wait_for_events&quot; method sleeps between comparisons of the filesystem snapshot it takes.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;http://rt.cpan.org/Public/Dist/Display.html?Name=File-ChangeNotify&gt; or via email to bug-file-changenotify@rt.cpan.org &lt;mailto:bug-file-changenotify@rt.cpan.org&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for File-ChangeNotify can be found at &lt;https://github.com/houseabsolute/File-ChangeNotify&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2009 - 2019 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
