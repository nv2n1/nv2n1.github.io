---
title: "File::ChangeNotify::Watcher(3)"
name: "file-changenotify-watcher"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-changenotify-watcher/"
description: "File::ChangeNotify::Watcher – Role consumed by all watchers"
---

<p>File::ChangeNotify::Watcher – Role consumed by all watchers</p> <h2>VERSION</h2>
<p>version 0.31</p> <h2>SYNOPSIS</h2>
<pre><code>    my $watcher =
        File::ChangeNotify-&gt;instantiate_watcher
            ( directories =&gt; [ '/my/path', '/my/other' ],
              filter      =&gt; qr/\.(?:pm|conf|yml)$/,
              exclude     =&gt; ['t', 'root', qr(/(?!\.)[^/]+$),
                              sub { -e &amp;&amp; ! -r }],
            );
    if ( my @events = $watcher-&gt;new_events ) { ... }
    # blocking
    while ( my @events = $watcher-&gt;wait_for_events ) { ... }</code></pre><h2>DESCRIPTION</h2>
<p>A &quot;File::ChangeNotify::Watcher&quot; monitors a directory for changes made to any file. You can provide a regular expression to filter out files you are not interested in. It handles the addition of new subdirectories by adding them to the watch list.</p>
<p>Note that the actual granularity of what each watcher class reports may vary. Implementations that hook into some sort of kernel event interface (Inotify, for example) have much better knowledge of exactly what changes are happening than one implemented purely in userspace code (like the Default class).</p>
<p>By default, events are returned in the form of File::ChangeNotify::Event objects, but this can be overridden by providing an &quot;event_class&quot; attribute to the constructor.</p>
<p>You can block while waiting for events or do a non-blocking call asking for any new events since the last call (or since the watcher was instantiated). Different watchers will implement blocking in different ways, and the Default watcher just does a sleep loop.</p> <h2>METHODS</h2> <h3>File::ChangeNotify::Watcher::Subclass-&gt;new(...)</h3>
<p>This method creates a new watcher. It accepts the following arguments:</p>
<ul> <li>directories =&gt; $path</li> <li>directories =&gt; \@paths <p>This argument is required. It can be either one or many paths which should be watched for changes.</p> </li> <li>filter =&gt; qr/.../ <p>This is an optional regular expression that will be used to check if a file is of interest. This filter is only applied to files.</p> <p>By default, all files are included.</p> </li> <li>exclude =&gt; [...] <p>An optional arrayref of paths to exclude. This arrayref can contain plain strings, regular expressions, or subroutine references. If you provide a string it should contain the complete path to be excluded.</p> <p>If you provide a sub, it should return a true value for paths to be excluded e.g. &quot;exclude =&gt; [ sub { -e &amp;&amp; ! -r } ],&quot;. The path will be passed as the first argument to the subroutine as well as in a localized $_.</p> <p>The paths can be either directories or specific files. If the exclusion matches a directory, all of its files and subdirectories are ignored.</p> </li> <li>modify_includes_file_attributes <p>This can either be a boolean or an arrayref.</p> <p>If it is an arrayref then it should contain paths for which you want information about changes to the file's attributes. This arrayref can contain plain strings, regular expressions, or subroutine references. If you provide a string it should contain the complete path to be excluded.</p> <p>When this matches a file, then modify events for that file will include information about the file's before and after permissions and ownership when these change.</p> <p>See the File::ChangeNotify::Event documentation for details on what this looks like.</p> </li> <li>modify_includes_content <p>This can either be a boolean or an arrayref.</p> <p>If it is an arrayref then it should contain paths for which you want to see past and current content for a file when it is modified. This arrayref can contain plain strings, regular expressions, or subroutine references. If you provide a string it should contain the complete path to be excluded.</p> <p>When this matches a file, then modify events for that file will include information about the file's before and after content when it changes.</p> <p>See the File::ChangeNotify::Event documentation for details on what this looks like.</p> </li> <li>follow_symlinks =&gt; $bool <p>By default, symlinks are ignored. Set this to true to follow them.</p> <p>If this symlinks are being followed, symlinks to files and directories will be followed. Directories will be watched, and changes for directories and files reported.</p> </li> <li>sleep_interval =&gt; $number <p>For watchers which call &quot;sleep&quot; to implement the &quot;$watcher-&gt;wait_for_events&quot; method, this argument controls how long it sleeps for. The value is a number in seconds.</p> <p>The default is 2 seconds.</p> </li> <li>event_class =&gt; $class <p>This can be used to change the class used to report events. By default, this is File::ChangeNotify::Event.</p> </li>
</ul> <h3>$watcher-&gt;wait_for_events</h3>
<p>This method causes the watcher to block until it sees interesting events, and then return them as a list.</p>
<p>Some watcher subclasses may implement blocking as a sleep loop, while others may actually block.</p> <h3>$watcher-&gt;new_events</h3>
<p>This method returns a list of any interesting events seen since the last time the watcher checked.</p> <h3>$watcher-&gt;sees_all_events</h3>
<p>If this is true, the watcher will report on all events.</p>
<p>Some watchers, like the Default subclass, are not smart enough to track things like a file being created and then immediately deleted, and can only detect changes between snapshots of the file system.</p>
<p>Other watchers, like the Inotify subclass, see all events that happen and report on them.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;http://rt.cpan.org/Public/Dist/Display.html?Name=File-ChangeNotify&gt; or via email to bug-file-changenotify@rt.cpan.org &lt;mailto:bug-file-changenotify@rt.cpan.org&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for File-ChangeNotify can be found at &lt;https://github.com/houseabsolute/File-ChangeNotify&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2009 - 2019 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
