---
title: "Catalyst::Restarter(3)"
name: "catalyst-restarter"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-restarter/"
description: "Catalyst::Restarter – Uses File::ChangeNotify to check for changed files and restart the server"
---

<p>Catalyst::Restarter – Uses File::ChangeNotify to check for changed files and restart the server</p> <h2>SYNOPSIS</h2>
<pre><code>    my $class = Catalyst::Restarter-&gt;pick_subclass;
    my $restarter = $class-&gt;new(
        directories =&gt; '/path/to/MyApp',
        regex       =&gt; '\.yml$|\.yaml$|\.conf|\.pm$',
        start_sub =&gt; sub { ... }
    );
    $restarter-&gt;run_and_watch;</code></pre><h2>DESCRIPTION</h2>
<p>This is the base class for all restarters, and it also provide functionality for picking an appropriate restarter subclass for a given platform.</p>
<p>This class uses File::ChangeNotify to watch one or more directories of files and restart the Catalyst server when any of those files changes.</p> <h2>METHODS</h2> <h3>pick_subclass</h3>
<p>Returns the name of an appropriate subclass for the given platform.</p> <h3>new ( start_sub =&gt; sub { ... }, ... )</h3>
<p>This method creates a new restarter object, but should be called on a subclass, not this class.</p>
<p>The &quot;start_sub&quot; argument is required. This is a subroutine reference that can be used to start the Catalyst server.</p> <h3>run_and_watch</h3>
<p>This method forks, starts the server in a child process, and then watched for changed files in the parent. When files change, it kills the child, forks again, and starts a new server.</p> <h2>SEE ALSO</h2>
<p>Catalyst, File::ChangeNotify</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
