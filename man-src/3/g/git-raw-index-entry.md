---
title: "Git::Raw::Index::Entry(3)"
name: "git-raw-index-entry"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-index-entry/"
description: "Git::Raw::Index::Entry – Git index entry class"
---

<p>Git::Raw::Index::Entry – Git index entry class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::Index::Entry represents an index entry in a Git repository index.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>id( )</h3>
<p>Retrieve the id of the index entry as a string.</p> <h3>is_conflict( )</h3>
<p>Check if the entry has a non-zero stage entry.</p> <h3>mode( )</h3>
<p>Retrieve the mode of the index entry. Note that this is returned as a number, not a string.</p> <h3>path( )</h3>
<p>Retrieve the path of the index entry.</p> <h3>size( )</h3>
<p>Retrieve the size of the index entry.</p> <h3>stage( )</h3>
<p>Retrieve the stage number for the index entry.</p> <h3>blob( )</h3>
<p>Retrieve the blob for the the index entry. Returns a Git::Raw::Blob object.</p> <h3>clone( $path )</h3>
<p>Clone the entry, but use $path as the entry's path. <b>WARNING</b>: Use with caution. This is only useful for scenarios where a conflict entry should be added to the index where $path should be used.</p> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2014 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
