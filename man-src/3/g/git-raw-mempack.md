---
title: "Git::Raw::Mempack(3)"
name: "git-raw-mempack"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-mempack/"
description: "Git::Raw::Mempack – Git in-memory object database class"
---

<p>Git::Raw::Mempack – Git in-memory object database class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>SYNOPSIS</h2>
<pre><code>        use Git::Raw;
        my $mempack = Git::Raw::Mempack -&gt; new;
        my $odb = $repo -&gt; odb;
        $odb -&gt; add_backend($mempack, 99);
        # Create blobs, trees and commits...
        # Index the packfile and persist
        my $odb_path = catfile($repo -&gt; path, 'objects');
        my $tp = Git::Raw::TransferProgress -&gt; new;
        my $indexer = Git::Raw::Indexer -&gt; new($odb_path, $odb);
        my $pack = $mempack -&gt; dump($repo);
        $indexer -&gt; append($pack, $tp);
        $indexer -&gt; commit($tp);</code></pre><h2>DESCRIPTION</h2>
<p>A Git::Raw::Mempack represents a git in-memory object database.</p> <h2>METHODS</h2> <h3>new( )</h3>
<p>Create a new mempack backend.</p> <h3>dump( $repo )</h3>
<p>Dump all the queued in-memory writes to a packfile. Returns the contents of the packfile. It is the caller's responsibility to ensure that the generated packfile is available to the repository.</p> <h3>reset( )</h3>
<p>Reset the mempack by clearing all the queued objects.</p> <h2>AUTHOR</h2>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2016 Jacques Germishuys.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
