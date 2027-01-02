---
title: "Git::Raw::Patch(3)"
name: "git-raw-patch"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-patch/"
description: "Git::Raw::Patch – Git patch class"
---

<p>Git::Raw::Patch – Git patch class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::Patch represents all the text diffs for a delta.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>buffer( )</h3>
<p>Get the content of a patch as a single diff text.</p> <h3>hunk_count( )</h3>
<p>Get the number of hunks in the patch.</p> <h3>hunks( [$index] )</h3>
<p>Returns a list of Git::Raw::Diff::Hunk objects. If $index is specified only the hunk at the specified index will be returned.</p> <h3>line_stats( )</h3>
<p>Get line counts of each type in the patch. Returns a hash with entries &quot;context&quot;, &quot;additions&quot; and &quot;deletions&quot;.</p> <h3>delta( )</h3>
<p>Get the delta associated with the patch. Returns a Git::Raw::Diff::Delta object.</p> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2014 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
