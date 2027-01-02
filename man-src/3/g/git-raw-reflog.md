---
title: "Git::Raw::Reflog(3)"
name: "git-raw-reflog"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-reflog/"
description: "Git::Raw::Reflog – Git reflog class"
---

<p>Git::Raw::Reflog – Git reflog class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>SYNOPSIS</h2>
<pre><code>    use Git::Raw;
    # open the Git repository at $path
    my $repo = Git::Raw::Repository -&gt; open($path);
    # get the master branch
    my $master = Git::Raw::Branch -&gt; lookup($repo, 'master', 1);
    # retrieve the reflog for 'master'
    my $reflog = $master -&gt; reflog;
    # print out reflog information
    my @entries = $reflog -&gt; entries;
    foreach my $entry (@entries) {
        my $committer = $entry -&gt; committer;
        print "Committer:", "\n";
        print "\t", "Name:   ", $committer -&gt; name, "\n";
        print "\t", "E-Mail  ", $committer -&gt; email, "\n";
        print "\t", "Time:   ", $committer -&gt; time, "\n";
        print "\t", "Offset: ", $committer -&gt; offset, "\n";
        print "\n";
        print "Message: ", $entry -&gt; message, "\n";
        print "Old id:  ", $entry -&gt; old_id, "\n";
        print "New id:  ", $entry -&gt; new_id, "\n";
    }
    # add a new entry to the reflog
    my $signature = Git::Raw::Signature -&gt; default($repo);
    $reflog -&gt; append("Hello", $signature);
    $reflog -&gt; write;
    # drop an entry from the reflog
    $reflog -&gt; drop(0);
    $reflog -&gt; write;
    # remove the reflog
    $reflog -&gt; delete;
    $reflog -&gt; write;</code></pre><h2>DESCRIPTION</h2>
<p>A &quot;Git::Raw::Reflog&quot; represents a Git reflog.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>open( $reference )</h3>
<p>Open the reflog for the reference $reference.</p> <h3>delete( )</h3>
<p>Delete the reflog for the reference.</p> <h3>append( $message [, $signature])</h3>
<p>Add a new entry to the reflog. If $signature is not provided, the default signature, &quot;Git::Raw::Signature-&gt;default()&quot; will be used.</p> <h3>drop( $index )</h3>
<p>Remove entry $index from the reflog.</p> <h3>write( )</h3>
<p>Write the reflog back to disk.</p> <h3>entry_count( )</h3>
<p>Retrieve the number of entries in the reflog.</p> <h3>entries( [$index, $count] )</h3>
<p>Retrieve a list of Git::Raw::Reflog::Entry objects.</p> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2014 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
