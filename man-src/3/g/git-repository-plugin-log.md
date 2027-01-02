---
title: "Git::Repository::Plugin::Log(3)"
name: "git-repository-plugin-log"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-repository-plugin-log/"
description: "Git::Repository::Plugin::Log – Add a log() method to Git::Repository"
---

<p>Git::Repository::Plugin::Log – Add a log() method to Git::Repository</p> <h2>SYNOPSIS</h2>
<pre><code>    # load the plugin
    use Git::Repository 'Log';
    my $r = Git::Repository-&gt;new();
    # get all log objects
    my @logs = $r-&gt;log(qw( --since=yesterday ));
    # get an iterator
    my $iter = $r-&gt;log(qw( --since=yesterday ));
    while ( my $log = $iter-&gt;next() ) {
        ...;
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module adds a new method to Git::Repository.</p> <h2>METHOD</h2> <h3>log</h3>
<pre>   # iterator
   my $iter = $r-&gt;log( @args );
   # all Git::Repository::Log objects obtained from the log
   my @logs = $r-&gt;log( @args );
</pre>
<p>Run &quot;git log&quot; with the given arguments.</p>
<p>In scalar context, returns a Git::Repository::Log::Iterator object, which can return Git::Repository::Log objects on demand.</p>
<p>In list context, returns the full list Git::Repository::Log objects. Note that this can be very memory-intensive.</p>
<p>See Git::Repository::Log::Iterator's documentation for details about how parameters are handled.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Many thanks to Aristotle Pagaltzis who requested a &quot;log()&quot; method in the first place, and for very interesting conversations on the topic.</p> <h2>SEE ALSO</h2>
<p>Git::Repository::Plugin, Git::Repository::Log::Iterator, Git::Repository::Log.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010-2016 Philippe Bruhat (BooK), all rights reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
