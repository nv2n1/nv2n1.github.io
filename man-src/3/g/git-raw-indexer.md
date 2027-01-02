---
title: "Git::Raw::Indexer(3)"
name: "git-raw-indexer"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-indexer/"
description: "Git::Raw::Indexer – Git indexer class"
---

<p>Git::Raw::Indexer – Git indexer class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::Indexer represents a git indexer object.</p> <h2>METHODS</h2> <h3>new( $directory, $odb )</h3>
<p>Create a new indexer. $directory is the directory where the packfile and index should be stored.</p> <h3>append( $data, $progress )</h3>
<p>Add $data to the indexer. $progress should be a Git::Raw::TransferProgress object.</p> <h3>commit( $progress )</h3>
<p>Finalize the pack and index. This will resolve any pending deltas and write out the index file. $progress should be a Git::Raw::TransferProgress object.</p> <h3>hash( )</h3>
<p>Retrieve the packfile's hash. A packfile's name is derived from the sorted hashing of all object names. This is only correct after the index has been finalized.</p> <h2>AUTHOR</h2>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2016 Jacques Germishuys.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
