---
title: "Git::Raw::Merge::File::Result(3)"
name: "git-raw-merge-file-result"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-merge-file-result/"
description: "Git::Raw::Merge::File::Result – Git merge result class"
---

<p>Git::Raw::Merge::File::Result – Git merge result class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::Merge::File::Results represents the result of a file merge.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>automergeable( )</h3>
<p>Return a truthy value if the file was automerged, or a false value if the content contains conflict markers.</p> <h3>content( )</h3>
<p>The contents of the merge.</p> <h3>path( )</h3>
<p>The path that the resultant merge file should use, or &quot;undef&quot; if a filename conflict would occur.</p> <h2>AUTHOR</h2>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2014 Jacques Germishuys.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
