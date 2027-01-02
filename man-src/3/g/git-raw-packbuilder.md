---
title: "Git::Raw::Packbuilder(3)"
name: "git-raw-packbuilder"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-packbuilder/"
description: "Git::Raw::Packbuilder – Git packbuilder class"
---

<p>Git::Raw::Packbuilder – Git packbuilder class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>SYNOPSIS</h2>
<pre><code>        use File::Spec::Functions qw(catfile);
        use Git::Raw;
        my $pb = Git::Raw::Packbuilder -&gt; new($repo);
        $pb -&gt; insert($commit);
        $pb -&gt; write(catfile($repo -&gt; path, 'objects', 'pack'));</code></pre><h2>DESCRIPTION</h2>
<p>A Git::Raw::Packbuilder represents a git packfile builder.</p> <h2>CONSTANTS</h2> <h3>ADDING_OBJECTS</h3>
<p>Objects are being added to the object database.</p> <h3>DELTAFICATION</h3>
<p>Deltas are calculated/resolved.</p> <h2>METHODS</h2> <h3>new( $repo )</h3>
<p>Create a new packbuilder.</p> <h3>insert( $object, [$recursive = 1] )</h3>
<p>Insert an object and by default its referenced objects. $object may be a Git::Raw::Commit, Git::Raw::Tree, Git::Raw::Blob or Git::Raw::Walker.</p> <h3>write( $path )</h3>
<p>Write the new pack and corresponding index file to $path.</p> <h3>written( )</h3>
<p>Retrieve the number of objects the packbuilder has already written out.</p> <h3>object_count( )</h3>
<p>Retrieve the total number of objects the packbuilder will write out.</p> <h3>threads( $count )</h3>
<p>Set number of threads to spawn. By default libgit2 won't spawn any threads at all; when set to 0, libgit2 will autodetect the number of CPUs.</p> <h3>hash( )</h3>
<p>Get the packfile's hash. A packfile's name is derived from the sorted hashing of all object names. This is only correct after the packfile has been written.</p> <h3>callbacks( \%callbacks )</h3>
<p>Set the callbacks for the packbuilder. See &quot;CALLBACKS&quot;.</p> <h2>CALLBACKS</h2> <h3>pack_progress</h3>
<p>During the packing of new data, this will regularly be called with the progress of the pack operation. Be aware that this is called inline with pack building operations, so performance may be affected. The callback receives the following integers: $stage, $current and $total.</p> <h3>transfer_progress</h3>
<p>This will be regularly called with the current count of progress done by the indexer. The callback receives the following integers: $total_objects, $received_objects, $local_objects, $total_deltas, $indexed_deltas and $received_bytes.</p> <h2>AUTHOR</h2>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2015 Jacques Germishuys.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
