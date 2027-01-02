---
title: "File::ChangeNotify(3)"
name: "file-changenotify"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-changenotify/"
description: "File::ChangeNotify – Watch for changes to files, cross-platform style"
---

<p>File::ChangeNotify – Watch for changes to files, cross-platform style</p> <h2>VERSION</h2>
<p>version 0.31</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::ChangeNotify;
    my $watcher =
        File::ChangeNotify-&gt;instantiate_watcher
            ( directories =&gt; [ '/my/path', '/my/other' ],
              filter      =&gt; qr/\.(?:pm|conf|yml)$/,
            );
    if ( my @events = $watcher-&gt;new_events ) { ... }
    # blocking
    while ( my @events = $watcher-&gt;wait_for_events ) { ... }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an API for creating a File::ChangeNotify::Watcher subclass that will work on your platform.</p>
<p>Most of the documentation for this distro is in File::ChangeNotify::Watcher.</p> <h2>METHODS</h2>
<p>This class provides the following methods:</p> <h3>File::ChangeNotify-&gt;instantiate_watcher(...)</h3>
<p>This method looks at each available subclass of File::ChangeNotify::Watcher and instantiates the first one it can load, using the arguments you provided.</p>
<p>It always tries to use the File::ChangeNotify::Watcher::Default class last, on the assumption that any other class that is available is a better option.</p> <h3>File::ChangeNotify-&gt;usable_classes</h3>
<p>Returns a list of all the loadable File::ChangeNotify::Watcher subclasses except for File::ChangeNotify::Watcher::Default, which is always usable.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;http://rt.cpan.org/Public/Dist/Display.html?Name=File-ChangeNotify&gt; or via email to bug-file-changenotify@rt.cpan.org &lt;mailto:bug-file-changenotify@rt.cpan.org&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for File-ChangeNotify can be found at &lt;https://github.com/houseabsolute/File-ChangeNotify&gt;.</p> <h2>DONATIONS</h2>
<p>If you'd like to thank me for the work I've done on this module, please consider making a &quot;donation&quot; to me via PayPal. I spend a lot of free time creating free software, and would appreciate any support you'd care to offer.</p>
<p>Please note that <b>I am not suggesting that you must do this</b> in order for me to continue working on this particular software. I will continue to do so, inasmuch as I have in the past, for as long as it interests me.</p>
<p>Similarly, a donation made in this way will probably not make me work on this software much more, unless I get so many donations that I can consider working on free software full time (let's all have a chuckle at that together).</p>
<p>To donate, log into PayPal and send money to autarch@urth.org, or use the button at &lt;http://www.urth.org/~autarch/fs-donation.html&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Aaron Crane &lt;arc@cpan.org&gt;</li> <li>H. Merijn Branch &lt;h.m.brand@xs4all.nl&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2009 - 2019 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
