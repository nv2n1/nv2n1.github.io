---
title: "File::ChangeNotify::Event(3)"
name: "file-changenotify-event"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-changenotify-event/"
description: "File::ChangeNotify::Event – Class for file change events"
---

<p>File::ChangeNotify::Event – Class for file change events</p> <h2>VERSION</h2>
<p>version 0.31</p> <h2>SYNOPSIS</h2>
<pre><code>    my $watcher = File::ChangeNotify-&gt;instantiate_watcher(
        directories =&gt; [ '/my/path', '/my/other' ],
        filter      =&gt; qr/\.(?:pm|conf|yml)$/,
        exclude =&gt; [ 't', 'root', qr(/(?!\.)[^/]+$) ],
    );
    for my $event ( $watcher-&gt;new_events ) {
        print $event-&gt;path, ' - ', $event-&gt;type, "\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>This class provides information about a change to a specific file or directory.</p> <h2>METHODS</h2> <h3>File::ChangeNotify::Event-&gt;new(...)</h3>
<p>This method creates a new event. It accepts the following arguments:</p>
<ul> <li>path =&gt; $path <p>The full path to the file or directory that changed.</p> </li> <li>type =&gt; $type <p>The type of event. This must be one of &quot;create&quot;, &quot;modify&quot;, &quot;delete&quot;, or &quot;unknown&quot;.</p> </li>
</ul> <h3>$event-&gt;path</h3>
<p>Returns the path of the changed file or directory.</p> <h3>$event-&gt;type</h3>
<p>Returns the type of event.</p> <h3>$event-&gt;has_attributes</h3>
<p>This returns true for modify events which include information about a path's attribute changes.</p> <h3>$event-&gt;attributes</h3>
<p>If the event includes information about changes to a path's attributes, then this returns a two-element arrayref. Each element is in turn a hashref which will contain at least one of the following keys:</p>
<ul> <li>permissions <p>The permissions mask for the path.</p> </li> <li>uid <p>The user id that owns the path.</p> </li> <li>gid <p>The group id that owns the path.</p> </li>
</ul>
<p>Note that only keys which changed will be included.</p> <h3>$event-&gt;has_content</h3>
<p>This returns true for modify events which include information about a file's content.</p> <h3>$event-&gt;content</h3>
<p>This returns a two-element arrayref where the first element is the old content and the second is the new content.</p>
<p><b>Note that this content is stored as bytes, not UTF-8. You will need to</b> <b>explicitly call </b><b>&quot;Encode::decode&quot;</b><b> on the content to make it UTF-8.</b> This is done because there's no reason you couldn't use this feature with file's containing any sort of binary data.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;http://rt.cpan.org/Public/Dist/Display.html?Name=File-ChangeNotify&gt; or via email to bug-file-changenotify@rt.cpan.org &lt;mailto:bug-file-changenotify@rt.cpan.org&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for File-ChangeNotify can be found at &lt;https://github.com/houseabsolute/File-ChangeNotify&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2009 - 2019 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
