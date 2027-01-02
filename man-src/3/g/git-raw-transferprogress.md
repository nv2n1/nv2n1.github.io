---
title: "Git::Raw::TransferProgress(3)"
name: "git-raw-transferprogress"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-transferprogress/"
description: "Git::Raw::TransferProgress – Git transfer progress class"
---

<p>Git::Raw::TransferProgress – Git transfer progress class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::TransferProgress represents it indexer object.</p> <h2>METHODS</h2> <h3>new( )</h3>
<p>Create a new transfer progress object.</p> <h3>total_objects( )</h3>
<p>Number of objects in the packfile being downloaded.</p> <h3>indexed_objects( )</h3>
<p>Received objects that have been hashed.</p> <h3>received_objects( )</h3>
<p>Objects which have been downloaded</p> <h3>local_objects( )</h3>
<p>Locally-available objects that have been injected in order to fix a thin pack.</p> <h3>total_deltas( )</h3> <h3>indexed_deltas( )</h3> <h3>received_bytes( )</h3>
<p>Size of the packfile received up to now.</p> <h2>AUTHOR</h2>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2016 Jacques Germishuys.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
